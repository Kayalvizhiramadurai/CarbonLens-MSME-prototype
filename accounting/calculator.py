"""Modules 3 & 4: Scope 1/2/3 accounting using Indian emission factors."""
from pathlib import Path
import pandas as pd

FACTORS_PATH = Path(__file__).resolve().parents[1] / "data" / "emission_factors.csv"


def load_factors(path=FACTORS_PATH) -> pd.DataFrame:
    return pd.read_csv(path).set_index("source_key")


def calculate(source_key: str, quantity: float, factors: pd.DataFrame | None = None) -> dict:
    """emissions (kgCO2e) = quantity x factor"""
    factors = factors if factors is not None else load_factors()
    if source_key not in factors.index:
        raise KeyError(f"Unknown source: {source_key}")
    row = factors.loc[source_key]
    return {
        "source": source_key,
        "quantity": quantity,
        "unit": row["unit"],
        "scope": int(row["scope"]),
        "kgco2e": quantity * float(row["factor_kgco2e_per_unit"]),
    }


def summarize(entries: list[dict]) -> dict:
    """Total emissions per scope from a list of calculate() results."""
    totals = {1: 0.0, 2: 0.0, 3: 0.0}
    for e in entries:
        totals[e["scope"]] += e["kgco2e"]
    totals["total"] = sum(totals.values())
    return totals
