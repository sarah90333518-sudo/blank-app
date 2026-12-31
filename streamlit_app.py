from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="2027_지하주차장_배차_현황",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# 게임이 브라우저 화면을 꽉 채우도록 Streamlit 기본 여백과 상단 바를 없앤다
st.html(
    """
<style>
header[data-testid="stHeader"], footer { display: none; }
.stMainBlockContainer, .block-container { padding: 0 !important; max-width: 100% !important; }
.stApp, .stMain { overflow: hidden; }
iframe { position: fixed; inset: 0; width: 100vw !important; height: 100dvh !important; border: 0; z-index: 10; }
</style>
"""
)

# 게임 본체는 game.html 한 파일에 모두 들어 있다
html = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
st.iframe(html, height=800)
