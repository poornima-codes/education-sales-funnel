# Education Sales Funnel & Conversion Analytics

A Streamlit dashboard for understanding the education admissions funnel.

## Features
- Filter by program, lead source and enquiry date.
- Calculate contact, counselling, application and admission conversion rates.
- Visualise stage drop-off, admissions by source and enquiry volume by program.
- Inspect and export filtered records.

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Data note
The supplied `funnel_data.csv` is fictional sample data intended to demonstrate the dashboard. Use anonymised, authorised data before drawing business conclusions.
