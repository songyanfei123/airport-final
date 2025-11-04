import os
import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="공항 데이터 조회 시스템", page_icon="✈️", layout="wide")

# ---------- Styles ----------
st.markdown("""
<style>
body { background: linear-gradient(135deg, #e0f7fa, #ffffff); font-family: 'Noto Sans KR', sans-serif; }
section.main > div { background: rgba(255,255,255,.86); padding: 2rem; border-radius: 14px; box-shadow: 0 4px 18px rgba(0,0,0,.06); }
h1,h2,h3 { color:#003366; }
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2965/2965567.png", width=80)
    st.title("설정")
    st.subheader("🔑 API 인증 정보")
    api_key_input = st.text_input("AERODATABOX_KEY 입력", type="password", placeholder="RapidAPI Key")
    st.markdown("---")
    st.subheader("📊 분석 설정")
    num_recommend = st.slider("조회할 공항 수", 1, 15, 5)
    st.markdown("---")
    st.caption("데이터 소스: AeroDataBox (RapidAPI)")

st.title("✈️ 공항 데이터 조회 시스템")
st.subheader("실시간 공항 정보 조회 및 분석 도구")
st.info("도시명 또는 공항 코드를 입력하고 조회를 시작하세요. 예) Seoul, ICN, Incheon")

# ---------- API ----------
API_HOST = "aerodatabox.p.rapidapi.com"
API_KEY = st.secrets.get("AERODATABOX_KEY") or os.environ.get("AERODATABOX_KEY") or api_key_input

def search_airports(term: str):
    if not API_KEY:
        st.warning("⚠️ AERODATABOX_KEY를 입력하거나 Secrets에 추가하세요.")
        return []
    url = f"https://{API_HOST}/airports/search/term/{term}"
    headers = {"x-rapidapi-key": API_KEY, "x-rapidapi-host": API_HOST}
    try:
        r = requests.get(url, headers=headers, timeout=20)
    except Exception as e:
        st.error(f"요청 실패: {e}")
        return []
    if r.status_code == 401:
        st.error("인증 실패(401): API Key가 올바른지 확인하세요.")
        return []
    if r.status_code == 404:
        st.error("경로 없음(404): 엔드포인트를 확인하세요. (이미 수정됨)")
        return []
    if r.status_code != 200:
        st.error(f"API 오류: {r.status_code} • {r.text[:200]}")
        return []
    js = r.json()
    items = js.get("items", js if isinstance(js, list) else [])
    return items

st.markdown("### 🌍 공항 검색")
term = st.text_input("도시명 또는 공항 코드", value="Seoul")

if st.button("검색 시작하기", use_container_width=True):
    items = search_airports(term.strip())
    if not items:
        st.warning("검색 결과가 없습니다.")
    else:
        df = pd.DataFrame([{
            "이름": it.get("name") or it.get("fullName"),
            "도시": it.get("municipalityName") or it.get("city"),
            "국가": (it.get("country") or {}).get("name") if isinstance(it.get("country"), dict) else it.get("countryName"),
            "IATA": it.get("iata") or it.get("iataCode"),
            "ICAO": it.get("icao") or it.get("icaoCode"),
        } for it in items[:num_recommend]])
        st.success(f"{len(df)}개의 공항 정보를 가져왔습니다.")
        st.dataframe(df, use_container_width=True)

st.markdown("---")
st.caption("© 2025 AeroDataBox API • Final endpoint: /airports/search/term/{term}")