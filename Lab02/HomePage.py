import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Lab02: Study & Mood Dashboard", page_icon="📊")

st.title("📊 Lab02 — Study & Mood Dashboard")
st.write(
    "This app collects some simple study data, stores it in **CSV** and **JSON**, "
    "and visualizes it on the *Visuals* page. Use the sidebar to navigate."
)

data_csv = Path("data.csv")
if data_csv.exists():
    df = pd.read_csv(data_csv)
    st.subheader("Current CSV Preview")
    if len(df) == 0:
        st.info("Your `data.csv` is empty. Add entries on **Survey**.")
    else:
        st.dataframe(df.tail(10), use_container_width=True)
else:
    st.warning("`data.csv` not found. Go to **Survey** to generate it.")

st.markdown("---")
st.markdown("**Tips**")
st.markdown(
    " Go to the survey page, and fill in the survey however you like"
)