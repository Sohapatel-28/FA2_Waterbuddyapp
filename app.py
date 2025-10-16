import streamlit as st
import random
import pandas as pd
from datetime import date

# -----------------------------
# PAGE CONFIG & GLOBAL STYLE
# -----------------------------
st.set_page_config(page_title="WaterBuddy 💧", page_icon="💧", layout="centered")

st.markdown("""
<style>
@keyframes gradient {
  0% {background-position: 0% 50%;}
  50% {background-position: 100% 50%;}
  100% {background-position: 0% 50%;}
}
.stApp {
  background: linear-gradient(-45deg, #0072ff, #00c6ff, #4facfe, #00f2fe);
  background-size: 400% 400%;
  animation: gradient 15s ease infinite;
  color: white;
}
h1, h2, h3, h4 {
  text-align: center;
  color: #ffffff;
}
.stButton > button {
  background-color: #023e8a;
  color: white;
  font-size: 18px;
  padding: 10px 25px;
  border-radius: 10px;
  border: none;
}
.stButton > button:hover {
  background-color: #00b4d8;
  color: #001f3f;
  transform: scale(1.05);
}
.card {
  background: rgba(255, 255, 255, 0.07);
  padding: 20px;
  border-radius: 15px;
}
.stProgress > div > div {
  background-color: #00f2fe !important;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# SESSION VARIABLES
# -----------------------------
if "page" not in st.session_state: st.session_state.page = 0
if "age" not in st.session_state: st.session_state.age = None
if "weight" not in st.session_state: st.session_state.weight = None
if "goal" not in st.session_state: st.session_state.goal = 0.0
if "today_total" not in st.session_state: st.session_state.today_total = 0.0
if "history" not in st.session_state: st.session_state.history = []
if "streak" not in st.session_state: st.session_state.streak = 0

# -----------------------------
# HELPERS
# -----------------------------
def next_page(): st.session_state.page += 1
def prev_page(): st.session_state.page -= 1
def restart(): 
    for key in list(st.session_state.keys()): st.session_state.pop(key)

def save_today():
    today_str = date.today().isoformat()
    st.session_state.history.append({"date": today_str, "liters": st.session_state.today_total})
    st.session_state.history = st.session_state.history[-7:]

def fun_fact():
    return random.choice([
        "💧 Staying hydrated improves focus and memory.",
        "🥤 Water helps your body maintain energy levels.",
        "🌿 A glass of water in the morning boosts metabolism.",
        "🍋 Adding fruit to water can make it tastier and healthier.",
        "🚶‍♂️ Sip water before exercise to improve performance."
    ])

# -----------------------------
# PAGE 0 — WELCOME
# -----------------------------
if st.session_state.page == 0:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.image("https://cdn-icons-png.flaticon.com/512/2964/2964514.png", width=180)
    st.title("💧 Welcome to WaterBuddy 💧")
    st.write("Your personal hydration coach — track, learn, and stay healthy!")
    if st.button("🚀 Start Tracking"):
        next_page()
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PAGE 1 — AGE & WEIGHT
# -----------------------------
elif st.session_state.page == 1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("👤 Personalize Your Goal")
    st.session_state.age = st.number_input("Enter your Age (years):", min_value=5, max_value=120)
    st.session_state.weight = st.number_input("Enter your Weight (kg):", min_value=10, max_value=300)
    if st.button("✅ Calculate Daily Goal"):
        if st.session_state.weight:
            st.session_state.goal = round(st.session_state.weight * 0.035, 2)
            st.success(f"Your daily water goal: {st.session_state.goal} L")
            next_page()
    if st.button("⬅️ Back"):
        prev_page()
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PAGE 2 — WATER TRACKER
# -----------------------------
elif st.session_state.page == 2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("🚰 Daily Water Tracker")
    st.write(f"🎯 Daily Goal: {st.session_state.goal} L")
    with st.form("water_form"):
        amount = st.number_input("Add Water Intake (L):", step=0.1, min_value=0.0)
        submit = st.form_submit_button("➕ Add Water")
    if submit:
        remaining = round(st.session_state.goal - st.session_state.today_total, 2)
        if remaining <= 0:
            st.success("🎉 You've already hit your goal!")
        elif amount > remaining:
            st.warning(f"You can only add {remaining} L more today.")
        else:
            st.session_state.today_total += amount
            if st.session_state.today_total >= st.session_state.goal:
                st.success("✅ Goal Completed! Great job!")
            else:
                st.info("💪 Keep Going!")
            st.info(fun_fact())

    progress = st.session_state.today_total / st.session_state.goal if st.session_state.goal else 0
    st.progress(min(progress, 1.0))
    st.write(f"💧 Total Consumed: {st.session_state.today_total:.2f} L")

    if st.button("💾 Save Today's Intake"):
        save_today()
        st.success("Saved to 7-day history!")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back"):
            prev_page()
    with col2:
        if st.button("➡️ Next"):
            next_page()
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PAGE 3 — HEALTH TIPS
# -----------------------------
elif st.session_state.page == 3:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("💡 Daily Health Tip")
    st.success(fun_fact())
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back"):
            prev_page()
    with col2:
        if st.button("➡️ Next"):
            next_page()
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PAGE 4 — REWARDS
# -----------------------------
elif st.session_state.page == 4:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("🏆 Rewards & Achievements")
    if st.session_state.today_total >= st.session_state.goal:
        st.balloons()
        st.success("🎉 You reached today's goal! +1 Streak!")
        st.session_state.streak += 1
    else:
        st.info("🚀 Hit your daily goal to earn badges!")
    st.write(f"🔥 Current Streak: {st.session_state.streak} days")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back"):
            prev_page()
    with col2:
        if st.button("➡️ Next"):
            next_page()
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PAGE 5 — 7-DAY HISTORY
# -----------------------------
elif st.session_state.page == 5:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("📊 7-Day Hydration History")
    if st.session_state.history:
        df = pd.DataFrame(st.session_state.history)
        df = df.set_index("date")
        st.bar_chart(df["liters"])
        st.table(df)
    else:
        st.info("No history yet — track and save water intake!")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Back"):
            prev_page()
    with col2:
        if st.button("➡️ Next"):
            next_page()
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------
# PAGE 6 — SUMMARY
# -----------------------------
elif st.session_state.page == 6:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.header("📈 Weekly Summary")
    total = sum([h["liters"] for h in st.session_state.history])
    st.metric("7-Day Total Water", f"{total:.2f} L")
    st.metric("Current Streak", f"{st.session_state.streak} days")
    if st.button("🔁 Restart App"):
        restart()
    if st.button("⬅️ Back"):
        prev_page()
    st.markdown("</div>", unsafe_allow_html=True)


