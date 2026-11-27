# CarbonLens MSME

Carbon footprint tracking prototype for Indian MSMEs.

## Modules
| # | Module | File |
|---|--------|------|
| 1 | Bill/invoice reading (English + Hindi) | `ocr/extract.py` |
| 2 | One-tap correction & validation | `validation/store.py`, `app/streamlit_app.py` |
| 3 | Scope 1, 2, 3 accounting | `accounting/calculator.py` |
| 4 | Indian emission factors | `data/emission_factors.csv` |
| 5 | Dashboard | `app/streamlit_app.py` |
| 6 | Anomaly detection + 3-month forecast | `analytics/anomaly.py`, `analytics/forecast.py` |
| 7 | Sector benchmarking | `analytics/benchmark.py` |
| 8 | Recommendations ranked by payback | `analytics/recommend.py` |

## Setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
OCR needs the Tesseract program with Hindi data: install Tesseract, then the `hin` language pack.

## Run
```bash
streamlit run app/streamlit_app.py
pytest
```

## Important
Emission factors in `data/` are approximate placeholders. Replace them with
official values (CEA grid factor, IPCC/GHG Protocol India) before real use.
