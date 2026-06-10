import plotly.graph_objects as go
import streamlit as st
import sqlite3
import pandas as pd
from datetime import date
from pathlib import Path

st.set_page_config(
    page_title="LifeOps AI",
    page_icon="🚀",
    layout="centered"
)

# CSS
def load_css():
    css_path = Path(__file__).parent.parent / "assets" / "style.css"
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# DB 
conn = sqlite3.connect("lifeops.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name TEXT,
    priority TEXT,
    deadline TEXT,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS habits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    habit_name TEXT,
    completed INTEGER,
    date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS goals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    goal_name TEXT,
    target INTEGER,
    progress INTEGER
)
""")

conn.commit()

# TITLE 
st.markdown("""
<h1 style="color:white;">🚀 LifeOps AI</h1>
<h4 style="color:#cbd5e1;">Your Personal AI Productivity Operating System</h4>
""", unsafe_allow_html=True)

#  SIDEBAR
st.sidebar.markdown("# 🚀 LifeOps AI")

menu = st.sidebar.radio(
    "",
    ["🏠 Dashboard", "✅ Tasks", "🔥 Habits", "🎯 Goals"]
)

# DASHBOARD
if menu == "🏠 Dashboard":

    st.markdown("""
    <div class="glass-card">
        <h2>👋 Welcome Back</h2>
        <p>You completed 85% of your tasks this week.</p>
    </div>
    """, unsafe_allow_html=True)

    task_count = cursor.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    habit_count = cursor.execute("SELECT COUNT(*) FROM habits").fetchone()[0]
    goal_count = cursor.execute("SELECT COUNT(*) FROM goals").fetchone()[0]

    completed_tasks = cursor.execute(
        "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
    ).fetchone()[0]

    completed_habits = cursor.execute(
        "SELECT COUNT(*) FROM habits WHERE completed=1"
    ).fetchone()[0]

    total_tasks = max(task_count, 1)
    total_habits = max(habit_count, 1)

    task_score = (completed_tasks / total_tasks) * 40
    habit_score = (completed_habits / total_habits) * 30

    goals_df = pd.read_sql_query("SELECT * FROM goals", conn)

    goal_score = 0
    if not goals_df.empty:
        total_progress = 0
        for _, row in goals_df.iterrows():
            total_progress += min(row["progress"] / row["target"], 1)

        goal_score = (total_progress / len(goals_df)) * 30

    life_score = int(task_score + habit_score + goal_score)

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.metric("Tasks", task_count)
    with col2:
        st.metric("Habits", habit_count)
    with col3:
        st.metric("Goals", goal_count)
    with col4:
        st.metric("Focus", "82%")
    with col5:
        st.metric("Life Score", life_score)

    st.subheader("📈 Productivity Trend")

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    productivity = [45, 60, 75, 50, 85, 70, 95]

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=days, y=productivity, mode="lines+markers"))

    fig.update_layout(
        template="plotly_dark",
        height=400,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )

    st.plotly_chart(fig, use_container_width=True)

# TASKS
elif menu == "✅ Tasks":

    st.header("✅ Task Manager")

    with st.form("task_form"):
        task_name = st.text_input("Task Name")

        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"]
        )

        deadline = st.date_input("Deadline")

        submit = st.form_submit_button("Add Task")

        if submit:
            cursor.execute("""
                INSERT INTO tasks (task_name, priority, deadline, status)
                VALUES (?, ?, ?, ?)
            """, (task_name, priority, str(deadline), "Pending"))

            conn.commit()
            st.success("Task Added Successfully")
            st.rerun()

    today = str(date.today())

    due_today = pd.read_sql_query(f"""
        SELECT * FROM tasks
        WHERE deadline='{today}'
        AND status='Pending'
    """, conn)

    if not due_today.empty:
        st.warning(f"⚠️ {len(due_today)} task(s) due today")

    filter_priority = st.selectbox(
        "Filter Tasks",
        ["All", "High", "Medium", "Low"]
    )

    if filter_priority == "All":
        query = "SELECT * FROM tasks"
    else:
        query = f"SELECT * FROM tasks WHERE priority='{filter_priority}'"

    tasks_df = pd.read_sql_query(query, conn)

    st.subheader("Task List")

    for _, row in tasks_df.iterrows():

        col1, col2, col3 = st.columns([6, 1, 1])

        with col1:
            st.write(f"**{row['task_name']}**")
            st.write(f"Priority: {row['priority']}")
            st.write(f"Status: {row['status']}")

        with col2:
            if row["status"] != "Completed":
                if st.button("✅", key=f"c_{row['id']}"):
                    cursor.execute("""
                        UPDATE tasks SET status='Completed' WHERE id=?
                    """, (row["id"],))
                    conn.commit()
                    st.rerun()

        with col3:
            if st.button("🗑️", key=f"d_{row['id']}"):
                cursor.execute("DELETE FROM tasks WHERE id=?", (row["id"],))
                conn.commit()
                st.rerun()

    completed = cursor.execute("""
        SELECT COUNT(*) FROM tasks WHERE status='Completed'
    """).fetchone()[0]

    pending = cursor.execute("""
        SELECT COUNT(*) FROM tasks WHERE status='Pending'
    """).fetchone()[0]

    st.subheader("📊 Task Analytics")
    st.metric("Completed", completed)
    st.metric("Pending", pending)


# HABITS
elif menu == "🔥 Habits":
    st.header("🔥 Habit Tracker")
    st.info("Habit page coming next")

# GOALS
elif menu == "🎯 Goals":
    st.header("🎯 Goal Tracker")
    st.info("Goal page coming next")