import pathlib

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="원료 함량 자동 계산기",
    page_icon="🧴",
    layout="wide",
)

# Streamlit 기본 여백/헤더를 최소화해서 HTML 디자인이 그대로 보이도록 처리
st.markdown(
    """
    <style>
        .block-container { padding: 0 !important; max-width: 100% !important; }
        header[data-testid="stHeader"] { background: transparent; }
        iframe { border: none; }
        body { background-color: #070B12; }
    </style>
    """,
    unsafe_allow_html=True,
)

HTML_PATH = pathlib.Path(__file__).parent / "ingredient_calculator.html"
html_code = HTML_PATH.read_text(encoding="utf-8")

# 원본 HTML(CSS/JS 포함)을 그대로 iframe에 렌더링
components.html(html_code, height=2400, scrolling=True)
