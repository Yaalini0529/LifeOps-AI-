import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))


import streamlit as st
import pandas as pd
from database.db import init_db
from assets.utils.style_loader import load_css

load_css()

conn, cursor = init_db()

st.title("Goal Tracker")

st.markdown(
    """
    <div class="page-header">
        <h1>Goal Tracker</h1>
        <p>Define your goals, set targets, and track progress over time.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.form("goal_form"):
    goal = st.text_input("Goal Name")
    target = st.number_input("Target", min_value=1)

    submit = st.form_submit_button("Add Goal")

    if submit:
        cursor.execute("""
            INSERT INTO goals (goal_name, target, progress)
            VALUES (?, ?, ?)
        """, (goal, target, 0))

        conn.commit()
        st.success("Goal Added!")
        st.rerun()

goals = pd.read_sql_query("SELECT * FROM goals", conn)

for _, row in goals.iterrows():

    st.write(f"**{row['goal_name']}**")

    progress = st.slider(
        "Progress",
        0,
        int(row["target"]),
        int(row["progress"]),
        key=f"g_{row['id']}"
    )

    cursor.execute("""
        UPDATE goals SET progress=? WHERE id=?
    """, (progress, row["id"]))

    conn.commit()