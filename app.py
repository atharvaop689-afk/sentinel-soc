import os
from datetime import datetime
import pandas as pd
import streamlit as st
import plotly.express as px
from detector import FEATURE_COLUMNS, load_or_train_model, make_demo_data, score_traffic

st.set_page_config(
    page_title="Sentinel SOC | Threat Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Lightweight demo gate only. For real deployment, use a proper identity provider.
def login_screen():
    st.markdown("<div class='login-wrap'>", unsafe_allow_html=True)
    st.markdown("## 🛡️ Sentinel SOC")
    st.caption("SECURITY OPERATIONS · DEMO ACCESS")
    st.info("Demo sign-in: username `admin`; password is set by the APP_PASSWORD environment variable (default: `demo1234`).")
    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Sign in", use_container_width=True)
    if submitted:
        expected = os.getenv("APP_PASSWORD", "demo1234")
        if username == "admin" and password == expected:
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("Incorrect username or password.")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<style>
.stApp { background: #0b1220; color: #e5edf8; }
[data-testid="stSidebar"] { background: #101a2b; border-right: 1px solid #26364d; }
.block-container { padding-top: 1.6rem; }
h1,h2,h3 { color: #edf4ff; }
.metric-card { background: linear-gradient(135deg,#14243a,#101a2b); border: 1px solid #2b405d; padding: 16px 18px; border-radius: 14px; }
.small-muted { color: #93a8c3; font-size: 0.82rem; }
div[data-testid="stMetric"] { background: #14243a; border: 1px solid #2b405d; padding: 12px 14px; border-radius: 12px; }
div[data-testid="stDataFrame"] { border: 1px solid #26364d; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

if not st.session_state.get("authenticated", False):
    login_screen()
    st.stop()

if "history" not in st.session_state:
    st.session_state["history"] = pd.DataFrame()
if "batch_no" not in st.session_state:
    st.session_state["batch_no"] = 0

model, _ = load_or_train_model()

with st.sidebar:
    st.markdown("## 🛡️ Sentinel SOC")
    st.caption("ML NETWORK MONITOR")
    page = st.radio("Navigation", ["Overview", "Traffic Explorer", "Alert History", "Project Guide"])
    st.divider()
    st.markdown("**Data source**")
    source = st.radio("Input mode", ["Synthetic demo traffic", "Upload CSV"])
    uploaded = None
    if source == "Upload CSV":
        uploaded = st.file_uploader("Upload flow CSV", type=["csv"])
    st.divider()
    if st.button("↻ Generate new demo batch", use_container_width=True):
        st.session_state["batch_no"] += 1
        batch = make_demo_data(n_normal=260, n_unusual=40, seed=17 + st.session_state["batch_no"])
        batch["batch"] = st.session_state["batch_no"]
        scored = score_traffic(model, batch)
        scored["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.session_state["history"] = pd.concat(
            [st.session_state["history"], scored], ignore_index=True
        ).tail(3000)
        st.session_state["latest"] = scored
        st.rerun()
    if st.button("Sign out", use_container_width=True):
        st.session_state["authenticated"] = False
        st.rerun()
    st.caption("Prototype · Not production monitoring")

if source == "Upload CSV" and uploaded is not None:
    try:
        current_raw = pd.read_csv(uploaded)
    except Exception as exc:
        st.error(f"Could not read CSV: {exc}")
        st.stop()
elif "latest" in st.session_state and source == "Synthetic demo traffic":
    current_raw = st.session_state["latest"].drop(
        columns=["anomaly_score", "prediction", "timestamp", "batch"], errors="ignore"
    )
else:
    current_raw = make_demo_data(n_normal=260, n_unusual=40, seed=17)

missing = [c for c in FEATURE_COLUMNS if c not in current_raw.columns]
if missing:
    st.error("CSV is missing required columns: " + ", ".join(missing))
    st.stop()

try:
    results = score_traffic(model, current_raw)
except Exception as exc:
    st.error(f"Unable to analyse this file: {exc}")
    st.stop()

results.insert(0, "flow_id", [f"FLOW-{i+1:04d}" for i in range(len(results))])
results["severity"] = results["prediction"].map({"Review": "Needs review", "Normal-like": "Low"})
results["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

alerts = results[results["prediction"] == "Review"].copy()
normal_count = int((results["prediction"] == "Normal-like").sum())
review_count = len(alerts)
review_pct = (review_count / len(results) * 100) if len(results) else 0

if page == "Overview":
    st.title("Security Operations Center")
    st.caption("Network anomaly monitoring · Machine-learning assisted triage")
    st.markdown(f"<span class='small-muted'>Last analysis: {datetime.now().strftime('%d %b %Y, %H:%M:%S')} · Current batch: {st.session_state['batch_no']}</span>", unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Flows analysed", f"{len(results):,}")
    m2.metric("Flagged for review", f"{review_count:,}", delta=f"{review_pct:.1f}% of flows")
    m3.metric("Normal-like", f"{normal_count:,}")
    m4.metric("Model", "Isolation Forest")
    st.divider()
    a, b = st.columns([1.35, 1])
    with a:
        st.subheader("Traffic classification")
        pie = pd.DataFrame({"Classification": ["Normal-like", "Needs review"], "Flows": [normal_count, review_count]})
        fig = px.pie(pie, names="Classification", values="Flows", hole=.62,
                     color="Classification",
                     color_discrete_map={"Normal-like": "#22c55e", "Needs review": "#f59e0b"})
        fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=20,b=10,l=10,r=10), legend_title="")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        st.subheader("Anomaly score spread")
        hist = px.histogram(results, x="anomaly_score", nbins=24, color="prediction",
                            color_discrete_map={"Normal-like": "#38bdf8", "Review": "#f59e0b"})
        hist.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", margin=dict(t=20,b=10,l=10,r=10))
        st.plotly_chart(hist, use_container_width=True)
    st.subheader("Priority review queue")
    if alerts.empty:
        st.success("No flows were flagged in this batch.")
    else:
        st.dataframe(alerts[["flow_id", "anomaly_score", "duration", "protocol", "src_bytes", "dst_bytes", "failed_connections", "severity"]].sort_values("anomaly_score", ascending=False), use_container_width=True, hide_index=True)
    st.download_button("⬇ Download current analysis CSV", results.to_csv(index=False).encode(), "sentinel_analysis.csv", "text/csv")

elif page == "Traffic Explorer":
    st.title("Traffic Explorer")
    st.caption("Filter and inspect individual network-flow summaries.")
    min_score = st.slider("Minimum anomaly score", float(results["anomaly_score"].min()), float(results["anomaly_score"].max()), float(results["anomaly_score"].min()))
    view = results[results["anomaly_score"] >= min_score]
    status_filter = st.multiselect("Classification", ["Normal-like", "Review"], default=["Normal-like", "Review"])
    view = view[view["prediction"].isin(status_filter)]
    st.write(f"Showing **{len(view)}** of **{len(results)}** flows")
    st.dataframe(view, use_container_width=True, hide_index=True)
    st.download_button("Export filtered flows", view.to_csv(index=False).encode(), "filtered_flows.csv", "text/csv")

elif page == "Alert History":
    st.title("Alert History")
    st.caption("History is stored in this browser session only; it resets when the app session ends.")
    history = st.session_state["history"]
    if history.empty:
        st.info("No generated demo batches saved yet. Use 'Generate new demo batch' in the sidebar.")
    else:
        hist_alerts = history[history["prediction"] == "Review"].copy()
        st.metric("Recorded review items", len(hist_alerts))
        st.dataframe(hist_alerts.sort_values("anomaly_score", ascending=False), use_container_width=True, hide_index=True)
        st.download_button("Download alert history", hist_alerts.to_csv(index=False).encode(), "alert_history.csv", "text/csv")
        if st.button("Clear session history"):
            st.session_state["history"] = pd.DataFrame()
            st.rerun()

else:
    st.title("Project Guide")
    st.markdown("""
    ### How it works
    1. The app reads network-flow summary fields.
    2. Missing numeric values are imputed and features standardised.
    3. An Isolation Forest estimates how unusual each flow is compared with a synthetic baseline.
    4. Unusual records are marked **Needs review** for a human analyst.

    ### Required CSV columns
    `duration`, `protocol`, `src_bytes`, `dst_bytes`, `packets`, `failed_connections`, `hour`

    ### Suggested final-year improvements
    - Train and evaluate on a documented, appropriately licensed dataset.
    - Add labelled ground truth and report precision, recall, F1-score and confusion matrix.
    - Add role-based access control, secure authentication and a database-backed audit log.
    - Validate alerts with an analyst before classifying any event as malicious.
    """)

st.caption("⚠️ Educational prototype. Synthetic demo traffic is not real network telemetry. An anomaly is not proof of malicious activity. Use only data you are authorised to analyse.")
