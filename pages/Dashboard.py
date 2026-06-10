import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))


import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from database.db import init_db
from database.roadmap_db import get_latest_roadmap_summary
from assets.utils.style_loader import load_css


def get_suggestions(cursor):
    suggestions = []

    pending_tasks = cursor.execute(
        "SELECT task_name FROM tasks WHERE status='Pending' ORDER BY deadline LIMIT 3"
    ).fetchall()
    if pending_tasks:
        task_names = ", ".join(task[0] for task in pending_tasks)
        suggestions.append(
            f"Focus on these pending tasks: **{task_names}**."
        )

    incomplete_habits = cursor.execute(
        "SELECT habit_name FROM habits WHERE completed=0 ORDER BY date DESC LIMIT 3"
    ).fetchall()
    if incomplete_habits:
        habit_names = ", ".join(habit[0].strip() or "Unnamed habit" for habit in incomplete_habits)
        if habit_names:
            suggestions.append(
                f"Try to complete these habits today — **{habit_names}**."
            )
        else:
            suggestions.append(
                "Try to complete your habits today."
            )

    low_goals = cursor.execute(
        "SELECT goal_name, progress, target FROM goals WHERE target > 0 AND progress < target * 0.5 ORDER BY progress / target ASC LIMIT 2"
    ).fetchall()
    if low_goals:
        goals = ", ".join(
            f"{goal[0]} ({goal[1]}/{goal[2]})" for goal in low_goals
        )
        suggestions.append(
            f"Progress is low on: **{goals}** — make these a priority."
        )

    if not suggestions:
        suggestions.append(
            "Great job! Everything looks on track today. Keep the momentum going."
        )

    return suggestions


LEVEL_MILESTONES = [
    {"level": 1, "title": "Beginner", "xp_threshold": 0},
    {"level": 5, "title": "Learner", "xp_threshold": 15},
    {"level": 10, "title": "Explorer", "xp_threshold": 30},
    {"level": 20, "title": "Builder", "xp_threshold": 50},
    {"level": 30, "title": "Expert", "xp_threshold": 70},
    {"level": 40, "title": "Master", "xp_threshold": 85},
    {"level": 50, "title": "Legend", "xp_threshold": 95},
]


def clean_display_text(text: str) -> str:
    if not text:
        return ""
    cleaned = text.replace("...", " ")
    cleaned = cleaned.replace("..", " ")
    cleaned = " ".join(cleaned.split())
    return cleaned.strip()


def get_level_milestone(xp: int) -> dict:
    milestone = LEVEL_MILESTONES[0]
    for candidate in LEVEL_MILESTONES:
        if xp >= candidate["xp_threshold"]:
            milestone = candidate
    return milestone


def get_next_milestone(xp: int):
    for candidate in LEVEL_MILESTONES:
        if xp < candidate["xp_threshold"]:
            return candidate
    return None


def get_progress_to_next_level(xp: int) -> int:
    current = get_level_milestone(xp)
    nxt = get_next_milestone(xp)
    if not nxt:
        return 100
    span = nxt["xp_threshold"] - current["xp_threshold"]
    if span <= 0:
        return 100
    return int(((xp - current["xp_threshold"]) / span) * 100)


load_css()

conn, cursor = init_db()

st.title("Dashboard")

st.markdown("""
<div class="page-header">
<h1>Dashboard</h1>
<p>Monitor your productivity score, completed habits, and goal progress from one central overview.</p>
</div>
<div class="feature-grid">
    <div class="feature-card">
        <h3>Performance at a glance</h3>
        <p>Track your most important metrics with a clean executive summary.</p>
    </div>
    <div class="feature-card">
        <h3>Focused recommendations</h3>
        <p>See the next actions that will move your projects and routines forward.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# counts
task_count = cursor.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
habit_count = cursor.execute("SELECT COUNT(*) FROM habits").fetchone()[0]
goal_count = cursor.execute("SELECT COUNT(*) FROM goals").fetchone()[0]

completed_tasks = cursor.execute(
    "SELECT COUNT(*) FROM tasks WHERE status='Completed'"
).fetchone()[0]

completed_habits = cursor.execute(
    "SELECT COUNT(*) FROM habits WHERE completed=1"
).fetchone()[0]

# safety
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

col1, col2, col3, col4 = st.columns(4)

col1.metric("Tasks", task_count)
col2.metric("Habits", habit_count)
col3.metric("Completed Habits", completed_habits)
col4.metric("Goals", goal_count)

st.metric(" Life Score", life_score)

xp_score = life_score
user_milestone = get_level_milestone(xp_score)
next_milestone = get_next_milestone(xp_score)
progress_to_next = get_progress_to_next_level(xp_score)

user_level = user_milestone["level"]
user_title = user_milestone["title"]

level_cols = st.columns([1, 1, 2])
level_cols[0].metric("Level", user_level)
level_cols[1].metric("Title", user_title)
level_cols[2].metric("XP", f"{xp_score} / 100")

if next_milestone:
    st.write(
        f"**Progress to next milestone:** {progress_to_next}% "
        f"towards {next_milestone['title']} ({next_milestone['level']})"
    )
else:
    st.write("**Max milestone reached.** You have unlocked Legend status.")

st.markdown(
    "**Level Ladder**  \n"
    "1: Beginner (0 XP) • 5: Learner (15 XP) • 10: Explorer (30 XP) • 20: Builder (50 XP) • "
    "30: Expert (70 XP) • 40: Master (85 XP) • 50: Legend (95 XP)"
)

roadmap_summary = get_latest_roadmap_summary(cursor)
if roadmap_summary:
    current_phase = clean_display_text(roadmap_summary["current_phase"])
    upcoming_task = clean_display_text(roadmap_summary["upcoming_task"])

    summary_cols = st.columns([1, 2, 2, 1])
    summary_cols[0].metric("Roadmap Progress", f"{roadmap_summary['progress']}%")
    summary_cols[1].markdown(f"**Current Phase**  \n{current_phase}")
    summary_cols[2].markdown(f"**Upcoming Task**  \n{upcoming_task}")
    summary_cols[3].metric("Target Date", roadmap_summary["target_date"])

completed_yesterday = cursor.execute(
    "SELECT COUNT(*) FROM tasks WHERE status='Completed' AND deadline=date('now', '-1 day')"
).fetchone()[0]
st.write(f"**Yesterday:** {completed_yesterday} completed tasks.")

suggestions = get_suggestions(cursor)
st.subheader("LifeOps AI Suggestions")
for suggestion in suggestions:
    st.info(suggestion)

st.subheader("Level Ladder")
st.markdown(
    "| Level | Title |\n"
    "|---|---|\n"
    "| 1 | Beginner |\n"
    "| 5 | Learner |\n"
    "| 10 | Explorer |\n"
    "| 20 | Builder |\n"
    "| 30 | Expert |\n"
    "| 40 | Master |\n"
    "| 50 | Legend |\n"
)

# chart
st.subheader("Productivity Trend")

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
productivity = [45, 60, 75, 50, 85, 70, 95]

fig = go.Figure()
fig.add_trace(go.Scatter(x=days, y=productivity, mode="lines+markers"))

fig.update_layout(template="plotly_dark")

st.plotly_chart(fig, use_container_width=True)