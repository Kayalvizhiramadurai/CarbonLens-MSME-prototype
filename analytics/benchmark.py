"""Module 7: compare against sector average."""
from pathlib import Path
import pandas as pd

PATH = Path(__file__).resolve().parents[1] / "data" / "sector_benchmarks.csv"


def compare(sector: str, total_kgco2e: float, turnover_lakh_inr: float) -> dict:
    bench = pd.read_csv(PATH).set_index("sector")
    avg = float(bench.loc[sector, "kgco2e_per_lakh_inr_turnover"])
    mine = total_kgco2e / turnover_lakh_inr
    return {"yours": mine, "sector_avg": avg,
            "status": "better than average" if mine < avg else "above average"}
