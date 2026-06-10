import streamlit as st
from assets.utils.style_loader import load_css

st.set_page_config(
    page_title="LifeOps AI",
    layout="wide"
)

load_css()

st.markdown(
    """
    <div class="page-header">
        <h1>
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" aria-hidden="true" role="img">
                <circle cx="12" cy="12" r="9" stroke-width="1.6" />
                <path d="M7.5 12.5l2.2 2.2L16.5 8" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
            LifeOps AI
        </h1>
        <p>Track your productivity, manage tasks, build habits, and plan your roadmap in one polished workspace.</p>
    </div>
    <div class="feature-grid">
        <div class="feature-card">
            <h3>Focused Planning</h3>
            <p>Organize your tasks, habits, and goals in a clear, professional workflow designed for high performance.</p>
        </div>
        <div class="feature-card">
            <h3>Insightful Progress</h3>
            <p>Monitor key metrics and trends with visual dashboards that keep your priorities in view.</p>
        </div>
        <div class="feature-card">
            <h3>Roadmap Intelligence</h3>
            <p>Generate structured plans with actionable phases, milestones, and recommended resources.</p>
        </div>
    </div>
    <div class="summary-card">
        <h3>Start with confidence</h3>
        <p>Use the navigation above to jump into your dashboard, task manager, goal tracker, habit builder, or AI roadmap workspace.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.success("Welcome back — your productivity suite is ready.")
