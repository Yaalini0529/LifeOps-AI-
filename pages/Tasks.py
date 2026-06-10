import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))



import streamlit as st
import pandas as pd
from datetime import date
from database.db import init_db
from assets.utils.style_loader import load_css

load_css()

conn, cursor = init_db()

st.title("Task Manager")

st.markdown(
    """
    <div class="page-header">
        <h1>Task Manager</h1>
        <p>Keep your priorities organized, track due dates, and complete tasks with a clean workflow.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ADD TASK
with st.form("task_form"):
    task_name = st.text_input("Task Name")
    priority = st.selectbox("Priority", ["High", "Medium", "Low"])
    deadline = st.date_input("Deadline")

    submit = st.form_submit_button("Add Task")

    if submit:
        cursor.execute("""
            INSERT INTO tasks (task_name, priority, deadline, status)
            VALUES (?, ?, ?, ?)
        """, (task_name, priority, str(deadline), "Pending"))

        conn.commit()
        st.success("Task Added!")
        st.rerun()

# DUE TODAY
today = str(date.today())

due_today = pd.read_sql_query(f"""
    SELECT * FROM tasks
    WHERE deadline='{today}' AND status='Pending'
""", conn)

if not due_today.empty:
    st.warning(f"{len(due_today)} tasks due today")

# FILTER
filter_priority = st.selectbox("Filter Tasks", ["All", "High", "Medium", "Low"])

if filter_priority == "All":
    query = "SELECT * FROM tasks"
else:
    query = f"SELECT * FROM tasks WHERE priority='{filter_priority}'"

tasks_df = pd.read_sql_query(query, conn)

st.subheader("Task List")

for _, row in tasks_df.iterrows():

    col1, col2, col3 = st.columns([6,1,1])

    with col1:
        st.write(f"**{row['task_name']}**")
        st.write(f"{row['priority']} | {row['status']}")

    with col2:
        if row["status"] != "Completed":
            if st.button("Mark Complete", key=f"c_{row['id']}"):
                cursor.execute(
                    "UPDATE tasks SET status='Completed' WHERE id=?",
                    (row["id"],)
                )
                conn.commit()
                st.rerun()

    with col3:
        if st.button("Delete", key=f"d_{row['id']}"):
            cursor.execute("DELETE FROM tasks WHERE id=?", (row["id"],))
            conn.commit()
            st.rerun()

# STATS
completed = cursor.execute(
    "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
).fetchone()[0]

pending = cursor.execute(
    "SELECT COUNT(*) FROM tasks WHERE status='Pending'"
).fetchone()[0]

st.subheader("Analytics")
st.metric("Completed", completed)
st.metric("Pending", pending)