import streamlit as st
import pandas as pd
import altair as alt
import json
from pathlib import Path

st.set_page_config(page_title="Visuals — Lab02", page_icon="📈")

st.title("📈 Visuals — Explore Your Data")

# Load CSV
csv_path = Path("data.csv")
if csv_path.exists():
    df = pd.read_csv(csv_path)
else:
    df = pd.DataFrame(columns=["timestamp", "date", "name", "topic", "hours", "mood", "notes"])

# Load JSON
json_path = Path("data.json")
if json_path.exists():
    with open(json_path) as f:
        jdata = json.load(f)
else:
    jdata = {"goals": []}

# Convert types safely
if "date" in df.columns:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
if "hours" in df.columns:
    df["hours"] = pd.to_numeric(df["hours"], errors="coerce")
if "mood" in df.columns:
    df["mood"] = pd.to_numeric(df["mood"], errors="coerce")

st.sidebar.header("Controls")

topics = ["All"] + sorted(df["topic"].dropna().unique().tolist()) if "topic" in df else ["All"]
names = ["All"] + sorted(df["name"].dropna().unique().tolist()) if "name" in df else ["All"]

topic_filter = st.sidebar.selectbox("Filter by topic", topics)
name_filter = st.sidebar.selectbox("Filter by name", names)

# Date range
if not df.empty and "date" in df:
    min_d, max_d = df["date"].min(), df["date"].max()
else:
    min_d, max_d = pd.to_datetime("2025-01-01"), pd.to_datetime("2025-12-31")
date_range = st.sidebar.date_input("Date range", (min_d, max_d))
start_d, end_d = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])

# Apply filters
dff = df.copy()
if "date" in dff:
    dff = dff[(dff["date"] >= start_d) & (dff["date"] <= end_d)]
if topic_filter != "All" and "topic" in dff:
    dff = dff[dff["topic"] == topic_filter]
if name_filter != "All" and "name" in dff:
    dff = dff[dff["name"] == name_filter]

st.markdown("### Graph 1: Hours Over Time (Line)")
if dff.empty:
    st.info("No data for the selected filters.")
else:
    chart = (
        alt.Chart(dff.dropna(subset=["date", "hours"]))
        .mark_line(point=True)
        .encode(
            x="date:T",
            y="hours:Q",
            color="topic:N",
            tooltip=["date", "topic", "hours", "mood"]
        )
    )
    st.altair_chart(chart, use_container_width=True)

st.markdown("### Graph 2: Hours vs Mood (Scatter)")
if dff.empty:
    st.info("No data for scatter plot.")
else:
    scatter = (
        alt.Chart(dff.dropna(subset=["hours", "mood"]))
        .mark_circle(size=100)
        .encode(
            x="hours:Q",
            y="mood:Q",
            color="topic:N",
            tooltip=["date", "topic", "hours", "mood"]
        )
    )
    st.altair_chart(scatter, use_container_width=True)

st.markdown("### Graph 3: Skill Goals (Bar)")
skills = pd.DataFrame(jdata.get("goals", []))
if skills.empty:
    st.info("No goals found in data.json.")
else:
    bar = (
        alt.Chart(skills)
        .mark_bar()
        .encode(
            x="skill:N",
            y="target_level:Q",
            tooltip=["skill", "target_level"]
        )
    )
    st.altair_chart(bar, use_container_width=True)
