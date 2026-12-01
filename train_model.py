from detector import FEATURE_COLUMNS, MODEL_PATH, build_model, make_demo_data
import joblib

if __name__ == "__main__":
    baseline = make_demo_data(n_normal=2500, n_unusual=0)
    model = build_model()
    model.fit(baseline[FEATURE_COLUMNS])
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"Saved model: {MODEL_PATH}")
