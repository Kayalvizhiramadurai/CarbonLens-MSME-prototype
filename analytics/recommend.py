"""Module 8: energy-saving recommendations ranked by payback."""
from pathlib import Path
import pandas as pd

PATH = Path(__file__).resolve().parents[1] / "data" / "recommendations.csv"


def ranked(sources_in_use: list[str]) -> pd.DataFrame:
    df = pd.read_csv(PATH)
    df = df[df["applies_to"].isin(sources_in_use)].copy()
    df["payback_years"] = (df["cost_inr"] / df["annual_saving_inr"]).round(2)
    return df.sort_values("payback_years").reset_index(drop=True)
