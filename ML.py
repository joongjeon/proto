import streamlit as st
import time

st.set_page_config(page_title="잠깐만요!", page_icon="😝", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Jua&display=swap');
* { font-family: 'Jua', sans-serif !important; }

.tease-title {
    font-size: 3rem;
    color: #e63946;
    text-align: center;
    margin-bottom: 10px;
    text-shadow: 3px 3px 0px #ffd6d6;
}

.face-container {
    display: flex;
    justify-content: center;
    margin: 20px 0;
}

@keyframes wiggle {
    0%,100% { transform: rotate(-8deg) scale(1); }
    25%      { transform: rotate(8deg) scale(1.07); }
    50%      { transform: rotate(-5deg) scale(1); }
    75%      { transform: rotate(5deg) scale(1.04); }
}
@keyframes tongue {
    0%,100% { transform: translateY(0px); }
    50%      { transform: translateY(14px); }
}
@keyframes blink {
    0%,90%,100% { transform: scaleY(1); }
    95%          { transform: scaleY(0.1); }
}
@keyframes bounce-text {
    0%,100% { transform: scale(1); }
    50%      { transform: scale(1.05); }
}

.face-svg {
    animation: wiggle 0.65s ease-in-out infinite;
    transform-origin: center;
    filter: drop-shadow(0 8px 24px rgba(230,57,70,0.3));
}
.tongue-g {
    animation: tongue 0.65s ease-in-out infinite;
    transform-origin: top center;
}
.eye-l { animation: blink 2.5s ease-in-out infinite; transform-origin: center; }
.eye-r { animation: blink 2.5s ease-in-out 0.15s infinite; transform-origin: center; }

.name-badge {
    text-align: center;
    font-size: 2.8rem;
    color: #e63946;
    margin: 10px 0 4px;
    animation: bounce-text 1s ease-in-out infinite;
    display: block;
}
.back-btn-wrap {
    display: flex;
    justify-content: center;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# ── 세션 상태 초기화 ──
if "show_tease" not in st.session_state:
    st.session_state.show_tease = False
if "username" not in st.session_state:
    st.session_state.username = ""
if "userage" not in st.session_state:
    st.session_state.userage = ""

# ══════════════════════════════
# SCREEN 1 : 이름 / 나이 입력
# ══════════════════════════════
if not st.session_state.show_tease:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<h1 style='text-align:center; color:#e63946;'>👋 잠깐만요!</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#aaa; font-size:0.95rem;'>간단한 정보를 입력해주세요</p>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        name = st.text_input("이름이 뭐예요?", placeholder="예: 홍길동")
        age  = st.text_input("나이가 어떻게 돼요?", placeholder="예: 42")

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("확인 ➜", use_container_width=True):
            if not name.strip():
                st.warning("이름을 입력해주세요!")
            elif not age.strip():
                st.warning("나이를 입력해주세요!")
            else:
                st.session_state.username = name.strip()
                st.session_state.userage  = age.strip()
                st.session_state.show_tease = True
                st.rerun()

# ══════════════════════════════
# SCREEN 2 : 혓바닥 놀리기
# ══════════════════════════════
else:
    name = st.session_state.username
    age  = st.session_state.userage

    st.markdown("<br>", unsafe_allow_html=True)

    # 혓바닥 얼굴 SVG
    st.markdown("""
    <div class="face-container">
      <svg class="face-svg" width="220" height="220" viewBox="0 0 220 220" xmlns="http://www.w3.org/2000/svg">
        <circle cx="110" cy="100" r="90" fill="#FFD166" />
        <ellipse cx="60"  cy="120" rx="22" ry="14" fill="#FF8FA3" opacity="0.5"/>
        <ellipse cx="160" cy="120" rx="22" ry="14" fill="#FF8FA3" opacity="0.5"/>
        <g class="eye-l" style="transform-origin:72px 85px">
          <ellipse cx="72" cy="85" rx="16" ry="18" fill="white"/>
          <circle  cx="75" cy="88" r="9"  fill="#333"/>
          <circle  cx="78" cy="84" r="3"  fill="white"/>
          <path d="M56 68 Q72 60 88 66" stroke="#333" stroke-width="4" fill="none" stroke-linecap="round"/>
        </g>
        <g class="eye-r" style="transform-origin:148px 85px">
          <ellipse cx="148" cy="85" rx="16" ry="18" fill="white"/>
          <circle  cx="151" cy="88" r="9"  fill="#333"/>
          <circle  cx="154" cy="84" r="3"  fill="white"/>
          <path d="M132 66 Q148 60 164 68" stroke="#333" stroke-width="4" fill="none" stroke-linecap="round"/>
        </g>
        <path d="M70 128 Q110 155 150 128" fill="#c0392b"/>
        <path d="M70 128 Q110 162 150 128" fill="#a93226"/>
        <rect x="82"  y="128" width="18" height="14" rx="3" fill="white"/>
        <rect x="101" y="128" width="18" height="14" rx="3" fill="white"/>
        <rect x="120" y="128" width="18" height="14" rx="3" fill="white"/>
        <g class="tongue-g" style="transform-origin:110px 145px">
          <ellipse cx="110" cy="158" rx="24" ry="30" fill="#e63946"/>
          <ellipse cx="110" cy="175" rx="10" ry="12" fill="#c0392b" opacity="0.5"/>
        </g>
      </svg>
    </div>
    """, unsafe_allow_html=True)

    # 이름 + 바부팅이
    st.markdown(f"<span class='name-badge'>{name} 바부팅이~ 😝</span>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center; color:#aaa; font-size:1rem;'>{age}살이나 먹고선~ ㅋㅋㅋ</p>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 돌아가기 버튼
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        if st.button("← 돌아가기", use_container_width=True):
            st.session_state.show_tease = False
            st.rerun()