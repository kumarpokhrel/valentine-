import streamlit as st
from datetime import datetime
import time
import streamlit.components.v1 as components

# ────────────────────────────────────────────────
#                PAGE CONFIGURATION
# ────────────────────────────────────────────────
st.set_page_config(
    page_title="Valentine Surprise ❤️",
    page_icon="❤️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ────────────────────────────────────────────────
#                SESSION STATE
# ────────────────────────────────────────────────
if "accepted" not in st.session_state:
    st.session_state.accepted = False

# ────────────────────────────────────────────────
#          PROPOSAL SCREEN (YES is now native)
# ────────────────────────────────────────────────
if not st.session_state.accepted:

    st.markdown(
        "<h1 style='text-align: center; color: #ff4b6e; font-size: 3.5rem; margin: 2rem 0;'>"
        "Will You Be My Valentine? 💖"
        "</h1>",
        unsafe_allow_html=True
    )

    # YES - native Streamlit button (main & reliable)
    col_yes, col_no = st.columns([1, 1])

    with col_yes:
        if st.button("**YES 💘**", type="primary", use_container_width=True):
            st.session_state.accepted = True
            st.rerun()

    with col_no:
        # Moving NO button (still using HTML/JS)
        components.html("""
        <style>
            #noBtn {
                position: relative;
                padding: 14px 32px;
                font-size: 1.4rem;
                background: #555;
                color: white;
                border: none;
                border-radius: 50px;
                cursor: pointer;
                font-weight: bold;
                box-shadow: 0 4px 12px rgba(0,0,0,0.2);
                transition: all 0.2s;
            }
            #noBtn:hover {
                background: #444;
            }
        </style>

        <button id="noBtn">NO 😢</button>

        <script>
        const btn = document.getElementById("noBtn");
        function moveButton() {
            const maxX = window.innerWidth - 200;
            const maxY = window.innerHeight - 150;
            const x = Math.random() * maxX;
            const y = Math.random() * maxY;
            btn.style.left = x + "px";
            btn.style.top = y + "px";
        }
        btn.addEventListener("mouseover", moveButton);
        btn.addEventListener("touchstart", moveButton);
        moveButton(); // initial position
        </script>
        """, height=300)

    # Optional cute message
    st.markdown(
        "<p style='text-align:center; color:#666; margin-top:2rem; font-size:1.2rem;'>"
        "Come on… you know you want to say YES 💕",
        unsafe_allow_html=True
    )

    # Optional hearts background during proposal
    components.html("""
    <style>
        .heart-bg {
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            pointer-events: none;
            z-index: -1;
            overflow: hidden;
        }
        .heart {
            position: absolute;
            font-size: 2rem;
            animation: float 12s linear infinite;
            opacity: 0.6;
        }
        @keyframes float {
            0% { transform: translateY(100vh) rotate(0deg); }
            100% { transform: translateY(-10vh) rotate(360deg); }
        }
    </style>
    <div class="heart-bg">
        <script>
        for (let i = 0; i < 15; i++) {
            let h = document.createElement("div");
            h.className = "heart";
            h.innerHTML = "❤️";
            h.style.left = Math.random() * 100 + "%";
            h.style.animationDelay = Math.random() * 8 + "s";
            h.style.animationDuration = (8 + Math.random() * 6) + "s";
            document.querySelector(".heart-bg").appendChild(h);
        }
        </script>
    </div>
    """, height=0)

    st.stop()

# ────────────────────────────────────────────────
#               MAIN VALENTINE PAGE
# ────────────────────────────────────────────────

# Background & styling
st.markdown("""
    <style>
    body { background-color: #fff0f5; }
    .main-title {
        text-align: center;
        font-size: 3.5rem;
        color: #ff4b6e;
        font-weight: bold;
        margin: 1.5rem 0;
    }
    .subtitle {
        text-align: center;
        font-size: 1.4rem;
        color: #555;
        margin-bottom: 2rem;
    }
    .love-box {
        background: #ffe6ec;
        padding: 1.8rem;
        border-radius: 16px;
        font-size: 1.25rem;
        line-height: 1.7;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(255,105,180,0.15);
    }
    .footer {
        text-align: center;
        color: #777;
        margin: 4rem 0 2rem;
        font-size: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Floating hearts
hearts_html = ""
for i in range(16):
    hearts_html += f'<div style="position:fixed; bottom:-40px; left:{i*6.5}%; font-size:2.2rem; animation: floatUp {8 + i*0.5}s linear infinite; animation-delay:{i*0.6}s;">❤️</div>'

st.markdown("""
<style>
@keyframes floatUp {
    0%   { transform: translateY(0); opacity: 0.9; }
    100% { transform: translateY(-120vh); opacity: 0; }
}
</style>
""", unsafe_allow_html=True)

st.markdown(hearts_html, unsafe_allow_html=True)

# Content
st.markdown('<div class="main-title">Happy Valentine’s Day ❤️</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">You said YES — this moment belongs to us now 💕</div>', unsafe_allow_html=True)

st.write("")

# Today's message
st.subheader("💌 Today's Special Message")
today = datetime.now().date()
valentine_week = {
    datetime(2026, 2, 7).date():  "🌹 Rose Day — A rose for the most beautiful soul.",
    datetime(2026, 2, 8).date():  "💍 Propose Day — You are my favorite person, today and always.",
    datetime(2026, 2, 9).date():  "🍫 Chocolate Day — Life is sweeter with you.",
    datetime(2026, 2,10).date():  "🧸 Teddy Day — Sending you the warmest virtual hug!",
    datetime(2026, 2,11).date():  "🤝 Promise Day — I promise to always care for you.",
    datetime(2026, 2,12).date():  "🤗 Hug Day — Imagine the tightest hug right now.",
    datetime(2026, 2,13).date():  "💋 Kiss Day — A day full of affection and smiles.",
    datetime(2026, 2,14).date():  "❤️ Valentine’s Day — You make my world brighter."
}
msg = valentine_week.get(today, "💖 Every day with you is special.")
st.markdown(f'<div class="love-box">{msg}</div>', unsafe_allow_html=True)

# Countdown
st.subheader("⏳ Countdown to Valentine’s Day")
valentine_date = datetime(2026, 2, 14)
remaining = valentine_date - datetime.now()

if remaining.total_seconds() > 0:
    days = remaining.days
    hours, rem = divmod(remaining.seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    text = f"💝 {days} Days {hours} Hours {minutes} Minutes {seconds} Seconds left 💝"
else:
    text = "💖 It's Valentine's Day!!! 💖"

st.markdown(f'<div class="love-box">{text}</div>', unsafe_allow_html=True)

# Love letter
st.subheader("📝 A Letter Just for You")
love_letter = """My Love ❤️,

Every second with you feels like magic.
Your smile is my favorite view,
your voice is my favorite sound,
and your heart is my favorite home.

No matter where life takes us,
I promise to walk every step with you.
I love you Babita more than words can say,

Happy Valentine’s Day meri mayalu 💖"""

placeholder = st.empty()
typed = ""
for char in love_letter:
    typed += char
    placeholder.markdown(f'<div class="love-box" style="min-height:180px;">{typed}</div>', unsafe_allow_html=True)
    time.sleep(0.025)

st.write("")

# Photos
st.subheader("📸 Our Memories")

cols = st.columns(3)

photos = [
    ("photos/photo1.jpg", "Our favorite moment ❤️"),
    ("photos/photo2.jpg", " Your smile💕"),
    ("photos/photo3.jpg", "Forever us 🌹")
]

for col, (path, caption) in zip(cols, photos):
    with col:
        st.image(path, caption=caption, use_container_width=True)

# Footer
st.markdown('<div class="footer">Made with ❤️ especially for you</div>', unsafe_allow_html=True)