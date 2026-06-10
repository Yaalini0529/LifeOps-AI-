
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import streamlit as st
from database.db import init_db
from assets.utils.style_loader import load_css
from utils import safe_rerun

load_css()

conn, cursor = init_db()

st.title("Habit Tracker")

st.markdown(
    """
    <div class="page-header">
        <h1>Habit Tracker</h1>
        <p>Build consistency with your daily habits and view progress at a glance.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.form("habit_form"):
    habit = st.text_input("Habit Name")
    submit = st.form_submit_button("Add Habit")

    if submit:
        cursor.execute("""
            INSERT INTO habits (habit_name, completed, date)
            VALUES (?, ?, date('now'))
        """, (habit, 0))

        conn.commit()
        st.success("Habit Added!")
        safe_rerun()

habits = cursor.execute("SELECT * FROM habits").fetchall()

for h in habits:
    completed = h[2] == 1
    col1, col2, col3 = st.columns([4,1,1])

    with col1:
        if completed:
            st.markdown(f"~~{h[1]}~~")
        else:
            st.write(h[1])

    with col2:
        if completed:
            st.button("Completed", key=f"complete_{h[0]}", disabled=True)
        else:
            if st.button("Complete", key=f"complete_{h[0]}"):
                cursor.execute(
                    "UPDATE habits SET completed=1 WHERE id=?",
                    (h[0],)
                )
                conn.commit()
                safe_rerun()

    with col3:
        if st.button("Delete", key=f"delete_{h[0]}"):
            cursor.execute(
                "DELETE FROM habits WHERE id=?",
                (h[0],)
            )
            conn.commit()
            safe_rerun()