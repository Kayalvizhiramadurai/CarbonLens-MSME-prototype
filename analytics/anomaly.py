"""Module 6a: anomaly detection with Isolation Forest."""
import pandas as pd
from sklearn.ensemble import IsolationForest


def detect(df: pd.DataFrame, cols: list[str], contamination: float = 0.1) -> pd.DataFrame:
    model = IsolationForest(contamination=contamination, random_state=42)
    out = df.copy()
    out["anomaly"] = model.fit_predict(out[cols]) == -1
    return out
