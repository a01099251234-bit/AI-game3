import random

import streamlit as st

st.set_page_config(page_title="영단어 게임", page_icon="📚", layout="centered")

QUESTIONS = [
    {"word": "curious", "meaning": "호기심이 많은", "options": ["조용한", "호기심이 많은", "기쁜", "배고픈"]},
    {"word": "imagine", "meaning": "상상하다", "options": ["기억하다", "상상하다", "사과하다", "배달하다"]},
    {"word": "protect", "meaning": "지키다", "options": ["배우다", "지키다", "잃다", "숨다"]},
    {"word": "ancient", "meaning": "오랜", "options": ["오랜", "빠른", "작은", "신나는"]},
    {"word": "discover", "meaning": "발견하다", "options": ["숨기다", "발견하다", "고르다", "달리다"]},
    {"word": "friendly", "meaning": "친절한", "options": ["친절한", "무서운", "어두운", "비싼"]},
    {"word": "because", "meaning": "왜냐하면", "options": ["그러나", "왜냐하면", "그래서", "아직"]},
    {"word": "difficult", "meaning": "어려운", "options": ["쉬운", "어려운", "맑은", "가벼운"]},
    {"word": "important", "meaning": "중요한", "options": ["작은", "중요한", "빠른", "차가운"]},
    {"word": "pioneer", "meaning": "선구자", "options": ["선구자", "학생", "의사", "야구선수"]},
]


def start_game():
    st.session_state.questions = random.sample(QUESTIONS, k=10)
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.selected_answer = None
    st.session_state.feedback = ""


if "questions" not in st.session_state:
    start_game()

st.title("📚 중학생 영단어 게임")
st.write("영단어의 뜻을 고르고, 점수를 쌓아보세요!")

with st.sidebar:
    st.header("게임 정보")
    st.write(f"현재 문제: {st.session_state.index + 1} / {len(st.session_state.questions)}")
    st.write(f"점수: {st.session_state.score}점")
    if st.button("새 게임 시작", use_container_width=True):
        start_game()

if st.session_state.index < len(st.session_state.questions):
    current = st.session_state.questions[st.session_state.index]
    st.progress((st.session_state.index + 1) / len(st.session_state.questions))

    st.subheader(f"Q{st.session_state.index + 1}. {current['word']}")
    st.write("이 단어의 뜻으로 가장 알맞은 것을 고르세요.")

    selected = st.radio(
        "선택하세요",
        current["options"],
        key="selected_answer",
        index=None,
    )

    if st.session_state.feedback:
        if st.session_state.feedback == "correct":
            st.success("정답입니다! 👏")
        else:
            st.error(f"아쉽습니다. 정답은 '{current['meaning']}'입니다.")

    if st.button("정답 확인", use_container_width=True):
        if selected is None:
            st.warning("먼저 정답을 선택해 주세요.")
        else:
            if selected == current["meaning"]:
                st.session_state.score += 1
                st.session_state.feedback = "correct"
            else:
                st.session_state.feedback = "wrong"

    if st.session_state.feedback and st.button("다음 문제", use_container_width=True):
        st.session_state.index += 1
        st.session_state.selected_answer = None
        st.session_state.feedback = ""
else:
    st.balloons()
    st.success("모든 문제를 끝냈습니다!")
    st.write(f"최종 점수: {st.session_state.score}점 / {len(st.session_state.questions)}문제")

    if st.button("다시 도전하기", use_container_width=True):
        start_game()
