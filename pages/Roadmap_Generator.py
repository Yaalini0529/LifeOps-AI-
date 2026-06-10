import sys
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import streamlit as st
from database.db import init_db
from database.roadmap_db import (
    get_all_roadmaps,
    get_roadmap_detail,
    save_roadmap,
    update_task_completion,
)
from services.roadmap_service import generate_roadmap
from assets.utils.style_loader import load_css
from utils import safe_rerun


st.set_page_config(
    page_title="Roadmap Generator",
    layout="wide",
)

load_css()

conn, cursor = init_db()

st.title("AI Roadmap Generator")

st.markdown(
    """
    <div class="page-header">
        <h1>AI Roadmap Generator</h1>
        <p>Create a structured plan to reach your learning or career goals with recommended phases and tasks.</p>
    </div>
    <div class="feature-grid">
        <div class="feature-card">
            <h3>Personalized strategy</h3>
            <p>Build a roadmap around your background, availability, and professional objectives.</p>
        </div>
        <div class="feature-card">
            <h3>Actionable milestones</h3>
            <p>Translate goals into phases, deadlines, and measurable tasks that keep you moving forward.</p>
        </div>
        <div class="feature-card">
            <h3>Resource-ready</h3>
            <p>Capture recommended learning materials and tools directly in your plan.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

user_type_options = [
    "Student",
    "College Student",
    "Working Professional",
    "Freelancer",
    "Entrepreneur",
]

goal_category_options = [
    "Machine Learning Engineer",
    "Software Engineer",
    "Data Scientist",
    "Web Development",
    "Mobile App Developer",
    "DevOps Engineer",
    "Data Engineer",
    "Product Manager",
    "Marketing Specialist",
    "Content Creator",
    "Finance Analyst",
    "Human Resources Professional",
    "Healthcare Administrator",
    "Education Specialist",
    "Cybersecurity Specialist",
    "UI/UX Designer",
    "Entrepreneur",
    "Product-Based Interview Prep",
]

current_level_options = ["Beginner", "Intermediate", "Advanced"]

with st.expander("Generate a new personalized roadmap", expanded=True):
    with st.form("roadmap_form"):
        goal = st.text_input(
            "Goal",
            placeholder="e.g., Become a Marketing Specialist or Healthcare Administrator",
            help="What is your target goal? (e.g., Become a Product Manager, Market a Brand, Lead a Healthcare Team, etc.)"
        )
        goal_category = st.selectbox("Goal Category", goal_category_options)
        user_type = st.selectbox("User Type", user_type_options)
        current_level = st.selectbox("Current Level", current_level_options)
        target_date = st.date_input("Target Date", min_value=date.today())
        weekly_hours = st.number_input(
            "Weekly Available Hours",
            min_value=1,
            max_value=80,
            value=10,
            help="How many hours can you dedicate each week?",
        )
        notes = st.text_area("Additional Notes")
        resources = st.text_area(
            "Recommended Resources",
            placeholder="List courses, books, videos, or links that will help you complete this roadmap.",
            help="Enter the resources and links needed to finish this roadmap.",
        )

        generate = st.form_submit_button("Generate Roadmap")

        if generate:
            if not goal.strip():
                st.error("Please enter a goal before generating the roadmap.")
            else:
                roadmap = generate_roadmap(
                    goal=goal.strip(),
                    goal_category=goal_category,
                    user_type=user_type,
                    current_level=current_level,
                    target_date=target_date,
                    weekly_hours=weekly_hours,
                    notes=notes.strip(),
                    resources=resources.strip(),
                )

                roadmap_id = save_roadmap(conn, cursor, roadmap)
                st.success("Roadmap generated successfully.")
                st.info(f"Roadmap saved with ID {roadmap_id}.")
                st.markdown(f"**Estimated completion:** {roadmap.estimated_completion}")
                st.markdown(f"**Summary:** {roadmap.goal_summary}")
                st.markdown(f"**Resources:** {roadmap.resources or 'No resources provided.'}")
                safe_rerun()


roadmaps = get_all_roadmaps(cursor)

st.markdown("---")

st.header("Saved Roadmaps")
if not roadmaps:
    st.info("No saved roadmaps yet. Create one above to begin tracking.")
else:
    roadmap_map = {
        f"{roadmap['goal']} — {roadmap['user_type']} ({roadmap['target_date']})": roadmap['id']
        for roadmap in roadmaps
    }
    selected_label = st.selectbox("Select roadmap", list(roadmap_map.keys()))
    selected_id = roadmap_map[selected_label]
    selected_roadmap = get_roadmap_detail(cursor, selected_id)

    if selected_roadmap:
        estimated_weeks = sum(phase['duration_weeks'] for phase in selected_roadmap['phases'])
        created_at = selected_roadmap.get('created_at')
        if created_at:
            created_date = date.fromisoformat(created_at[:10])
            estimated_completion = (created_date + timedelta(weeks=estimated_weeks)).isoformat()
        else:
            estimated_completion = date.today().isoformat()

        summary_cols = st.columns(4)
        summary_cols[0].metric("Goal", selected_roadmap["goal"])
        summary_cols[1].metric("Progress", f"{selected_roadmap['progress']}%")
        summary_cols[2].metric("Target Date", selected_roadmap["target_date"])
        summary_cols[3].metric("Estimated Completion", estimated_completion)

        st.markdown(
            f"<div class=\"roadmap-card\"><h4>Goal Summary</h4><p>{selected_roadmap['goal']}</p>"
            f"<p><strong>Category:</strong> {selected_roadmap['goal_category']} • "
            f"<strong>Level:</strong> {selected_roadmap['current_level']} • "
            f"<strong>Weekly Hours:</strong> {selected_roadmap['weekly_hours']}</p>"
            f"<p><strong>Notes:</strong> {selected_roadmap.get('notes') or 'No additional notes provided.'}</p>"
            f"<p><strong>Resources:</strong> {selected_roadmap.get('resources') or 'No resources added.'}</p></div>",
            unsafe_allow_html=True,
        )

        overall_progress = selected_roadmap["progress"] / 100
        st.progress(overall_progress)

        for phase in selected_roadmap["phases"]:
            expander_label = f"{phase['phase_name']} — {phase['status']} ({phase['progress']}%)"
            with st.expander(expander_label, expanded=False):
                st.write(phase["description"])
                st.progress(phase["progress"] / 100)
                st.write(f"**Duration:** {phase['duration_weeks']} week(s)")
                
                # Display phase-specific resources if available
                phase_resources = phase.get('resources')
                if phase_resources:
                    st.markdown(
                        f"<div class=\"resource-box\"><strong>📚 Recommended Resources:</strong><br>{phase_resources}</div>",
                        unsafe_allow_html=True,
                    )

                for task in phase["tasks"]:
                    cols = st.columns([5, 1])
                    task_label = (
                        f"{task['task_name']} (Completed)" if task['completed'] else f"{task['task_name']} (In progress)"
                    )
                    cols[0].markdown(
                        f"**{task_label}**  \nDue: {task['deadline']}"
                    )
                    if not task["completed"]:
                        if cols[1].button(
                            "Mark Complete",
                            key=f"task_button_{task['id']}",
                        ):
                            update_task_completion(conn, cursor, task["id"], completed=1)
                            safe_rerun()

        phase_count = len(selected_roadmap["phases"])
        task_count = sum(len(phase["tasks"]) for phase in selected_roadmap["phases"])
        completed_task_count = sum(
            1 for phase in selected_roadmap["phases"] for task in phase["tasks"] if task["completed"]
        )
        st.markdown(
            f"**Progress summary:** {completed_task_count}/{task_count} tasks completed across {phase_count} phases."
        )

        if completed_task_count == task_count:
            st.balloons()
