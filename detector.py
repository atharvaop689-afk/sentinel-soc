from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

FEATURE_COLUMNS = ["duration", "protocol", "src_bytes", "dst_bytes", "packets", "failed_connections", "hour"]
MODEL_PATH = Path(__file__).parent / "models" / "isolation_forest.joblib"

def make_demo_data(n_normal=260, n_unusual=40, seed=17):
    rng = np.random.default_rng(seed)
    normal = pd.DataFrame({
        "duration": rng.gamma(2.0, 1.8, n_normal),
        "protocol": rng.choice([0, 1, 2], n_normal, p=[.55, .35, .10]),
        "src_bytes": rng.lognormal(7.0, .8, n_normal),
        "dst_bytes": rng.lognormal(7.2, .85, n_normal),
        "packets": rng.poisson(18, n_normal) + 1,
        "failed_connections": rng.poisson(.15, n_normal),
        "hour": rng.integers(6, 23, n_normal),
    })
    unusual = pd.DataFrame({
        "duration": rng.choice([.01, 80, 160], n_unusual) + rng.random(n_unusual),
        "protocol": rng.choice([0, 1, 2], n_unusual),
        "src_bytes": rng.choice([1, 2_000_000], n_unusual) * rng.uniform(.7, 1.3, n_unusual),
        "dst_bytes": rng.choice([1, 2_500_000], n_unusual) * rng.uniform(.7, 1.3, n_unusual),
        "packets": rng.choice([1, 1200], n_unusual),
        "failed_connections": rng.integers(8, 35, n_unusual),
        "hour": rng.integers(0, 24, n_unusual),
    })
    return pd.concat([normal, unusual], ignore_index=True).sample(frac=1, random_state=seed).reset_index(drop=True)

def build_model():
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("detector", IsolationForest(n_estimators=180, contamination=.12, random_state=42))
    ])

def load_or_train_model():
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    if MODEL_PATH.exists():
        try:
            return joblib.load(MODEL_PATH), MODEL_PATH
        except Exception:
            pass
    baseline = make_demo_data(n_normal=1400, n_unusual=0)
    model = build_model()
    model.fit(baseline[FEATURE_COLUMNS])
    joblib.dump(model, MODEL_PATH)
    return model, MODEL_PATH

def score_traffic(model, frame):
    data = frame.copy()
    for col in FEATURE_COLUMNS:
        data[col] = pd.to_numeric(data[col], errors="coerce")
    scores = -model.decision_function(data[FEATURE_COLUMNS])
    labels = model.predict(data[FEATURE_COLUMNS])
    data["anomaly_score"] = np.round(scores, 4)
    data["prediction"] = np.where(labels == -1, "Review", "Normal-like")
    return data
