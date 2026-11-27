"""Module 5 (dashboard) + Module 2 UI. Run: streamlit run app/streamlit_app.py"""
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1]))

import pandas as pd
import plotly.express as px
import streamlit as st

from accounting.calculator import load_factors, calculate, summarize
from analytics.anomaly import detect
from analytics.forecast import forecast_next
from analytics.benchmark import compare
from analytics.recommend import ranked
from validation.store import validate, save_entry

st.set_page_config(page_title="CarbonLens MSME", layout="wide")
st.title("CarbonLens MSME")

factors = load_factors()
hist = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "sample_history.csv")

tab1, tab2, tab3 = st.tabs(["Dashboard", "Add / correct entry", "Savings"])

with tab1:
    entries = []
    for _, r in hist.iterrows():
        for s in ["electricity", "diesel", "lpg"]:
            entries.append(calculate(s, r[s], factors))
    totals = summarize(entries)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Scope 1 (kg)", f"{totals[1]:,.0f}")
    c2.metric("Scope 2 (kg)", f"{totals[2]:,.0f}")
    c3.metric("Scope 3 (kg)", f"{totals[3]:,.0f}")
    c4.metric("Total (kg)", f"{totals['total']:,.0f}")

    hist["kgco2e"] = [sum(calculate(s, r[s], factors)["kgco2e"] for s in ["electricity", "diesel", "lpg"])
                      for _, r in hist.iterrows()]
    flagged = detect(hist, ["electricity", "diesel", "lpg"])
    st.plotly_chart(px.line(flagged, x="month", y="kgco2e", markers=True,
                            color="anomaly", title="Monthly emissions (anomalies flagged)"),
                    use_container_width=True)
    st.write("3-month forecast (kgCO2e):", [round(v) for v in forecast_next(hist["kgco2e"].tolist())])

    sector = st.selectbox("Sector", ["textiles", "food_processing", "metal_fabrication", "plastics", "services"])
    turnover = st.number_input("Annual turnover (lakh INR)", value=100.0)
    st.write(compare(sector, totals["total"], turnover))

with tab2:
    month = st.text_input("Month (YYYY-MM)", "2025-01")
    src = st.selectbox("Source", list(factors.index))
    qty = st.number_input("Quantity", value=0.0)
    if st.button("Confirm & save"):
        errs = validate(src, qty)
        if errs:
            st.error("; ".join(errs))
        else:
            res = calculate(src, qty, factors)
            save_entry(month, src, qty, res["kgco2e"])
            st.success(f"Saved: {res['kgco2e']:.1f} kgCO2e (Scope {res['scope']})")

with tab3:
    st.dataframe(ranked(["electricity", "diesel", "lpg"]))
