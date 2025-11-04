# 공항 데이터 조회 시스템 — Final Endpoint Version

Uses **AeroDataBox (RapidAPI)** with the correct endpoint:
`https://aerodatabox.p.rapidapi.com/airports/search/term/{term}`

## Features
- No password
- Reads AERODATABOX_KEY from Streamlit Secrets or sidebar input
- City or airport code search
- Blue-white gradient UI

## Quick start
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Secrets (optional)
`.streamlit/secrets.toml`
```toml
AERODATABOX_KEY = "your_rapidapi_key"
```