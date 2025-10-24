
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime

st.set_page_config(page_title="Survey — Lab02", page_icon="📝")

st.title("📝 Survey — Add a Study Entry")
st.write(
    "Enter a quick log of your study session. Submissions are appended to **data.csv**."
)

# Inputs
col1, col2 = st.columns(2)
with col1:
    date_val = st.date_input("Date", value=None, format="YYYY-MM-DD")
    name = st.text_input("Your name")
    topic = st.text_input("Topic (e.g., 'Algorithms', 'Python')")
with col2:
    hours = st.number_input("Hours studied", min_value=0.0, max_value=24.0, step=0.5)
    mood = st.slider("Mood (1 = 😞, 5 = 😄)", min_value=1, max_value=5, value=3)
    notes = st.text_area("Notes (optional)")

# CSV path
csv_path = Path("data.csv")

# Ensure columns exist
cols = ["timestamp","date","name","topic","hours","mood","notes"]
if csv_path.exists():
    try:
        df = pd.read_csv(csv_path)
    except Exception:
        df = pd.DataFrame(columns=cols)
else:
    df = pd.DataFrame(columns=cols)

# Submit
if st.button("Append to CSV"):
    if not date_val or not name or not topic:
        st.error("Please fill out **Date**, **Your name**, and **Topic** before submitting.")
    else:
        new_row = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "date": str(date_val),
            "name": name.strip(),
            "topic": topic.strip(),
            "hours": float(hours),
            "mood": int(mood),
            "notes": notes.strip(),
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(csv_path, index=False)
        st.success("Entry saved to `data.csv`.")
        st.dataframe(df.tail(5), use_container_width=True)

st.markdown("---")
st.caption("Tip: Add a few entries so you have enough data to graph on the **Visuals** page.")
