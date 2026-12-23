from pathlib import Path
import streamlit as st

st.set_page_config(page_title="종이비행기 차원 여행", page_icon="✈️", layout="wide")
st.title("종이비행기 차원 여행")
st.iframe(Path(__file__).parent / "game.html", height=560)
st.caption("게임 화면을 한 번 클릭한 뒤 조작하세요. W 가속, S 감속, A·D 좌우, Space 상승, R 다시 시작 (휴대폰은 손가락을 대고 움직이세요)")
