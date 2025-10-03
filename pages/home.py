import streamlit as st
from datetime import datetime
from zoneinfo import ZoneInfo

st.set_page_config(page_title="Cricbuzz LiveStats — Home", page_icon="🏏", layout="wide")

st.title("🏏 Cricbuzz LiveStats — Home")
st.caption("Last opened: " + datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%Y-%m-%d %H:%M:%S IST"))

st.write(
    "Welcome to **Cricbuzz LiveStats** — a Streamlit dashboard powered by Cricbuzz API (RapidAPI) and MySQL."
)
st.write("- 🟢 Live Match Page — live matches (teams, venue, status)")
st.write("- ⭐ Top Player Stats — player rankings by format")
st.write("- 📊 SQL Queries & Analytics — 25 preset SQL insights")
st.write("- 🛠 CRUD Operations — add/update/delete players (extend to matches)")


st.subheader("🚀 Quick Navigation")

st.markdown("[🟢 Live Match Page](pages/Live_Match.py)")
st.markdown("[⭐ Top Player Stats](pages/Player_Stats.py)")
st.markdown("[📊 SQL Queries & Analytics](pages/SQL_Analytics.py)")
st.markdown("[🛠 CRUD Operations](pages/CRUD.py)")


st.divider()