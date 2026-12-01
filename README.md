# Sentinel SOC — Cybersecurity Threat Detection System (Pro Edition)

A defensive educational SOC-style dashboard for exploring network-flow anomalies using a scikit-learn Isolation Forest.

## What's upgraded
- Dark SOC-inspired interface
- Demo sign-in screen
- Overview dashboard with KPIs and interactive charts
- Traffic Explorer with score and classification filters
- Alert History for generated batches (session-only)
- CSV uploads and downloadable analysis reports
- Manual "Generate new demo batch" control for live-style demonstrations
- Project guide and configurable demo password

## Demo sign-in
- Username: `admin`
- Password: `demo1234` (default)

Change the password before sharing the app:
- Linux/macOS: `export APP_PASSWORD='your-long-random-password'`
- Windows PowerShell: `$env:APP_PASSWORD='your-long-random-password'`

**Security note:** The included sign-in is only a classroom/demo gate. It is not production authentication, does not hash credentials, and should not protect sensitive deployments. Use a proper identity provider and HTTPS for real use.

## Run locally
Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## CSV format
The uploaded CSV must include numeric columns:
`duration, protocol, src_bytes, dst_bytes, packets, failed_connections, hour`

A sample dataset is included at `data/sample_network_flows.csv`.

## Important limitations
- Built-in traffic is synthetic and not real telemetry.
- "Needs review" means unusual compared with the model's learned baseline; it is not a confirmed attack.
- The history is stored in Streamlit session memory and is cleared when the session ends.
- This is a learning prototype, not a production IDS/SIEM.
- Only analyse data you own or have permission to inspect.

## Recommended next steps for a strong academic project
1. Use a documented, appropriately licensed network intrusion dataset.
2. Split labelled data into train/validation/test sets.
3. Report precision, recall, F1-score, ROC-AUC (where appropriate), and confusion matrix.
4. Compare Isolation Forest with at least one supervised baseline when labels exist.
5. Document false positives, false negatives, data privacy and model limitations.
