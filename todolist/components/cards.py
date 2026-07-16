import streamlit as st
from typing import Dict, Any

def render_metric_card(title: str, value: Any, icon: str, color: str = "#4F46E5") -> None:
    """
    Renders a custom HTML metric card with glassmorphism style, shadows, and rounded corners.
    """
    st.markdown(
        f"""
        <div class="taskflow-metric-card">
            <div style="font-size: 1.75rem; margin-bottom: 5px;">{icon}</div>
            <div style="font-size: 0.75rem; color: var(--text-muted); font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em;">{title}</div>
            <div style="font-size: 1.75rem; font-weight: 700; color: {color}; margin-top: 5px;">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def render_task_card_html(task: Dict[str, Any]) -> str:
    """
    Generates HTML markup for a stylized task card.
    Priority determines the border-left indicator color.
    Status determines the badge background.
    """
    title = task.get("title", "")
    desc = task.get("description", "")
    priority = task.get("priority", "Low")
    category = task.get("category", "Personal")
    status = task.get("status", "Pending")
    due_date = task.get("due_date", "No Due Date")
    
    priority_class = f"priority-{priority.lower()}"
    badge_class = "badge-completed" if status == "Completed" else "badge-pending"
    
    priority_color = "#EF4444" if priority == "High" else "#F59E0B" if priority == "Medium" else "#10B981"
    
    html = f"""
    <div class="taskflow-card {priority_class}">
        <div class="flex-between" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
            <span class="badge {badge_class}">{status}</span>
            <span style="font-size: 0.75rem; font-weight: 600; color: var(--primary); background-color: rgba(79, 70, 229, 0.1); padding: 2.5px 8px; border-radius: 4px;">{category}</span>
        </div>
        <h4 style="margin: 8px 0 4px 0; font-size: 1.05rem; font-weight: 600; color: var(--text-main);">{title}</h4>
        <p style="margin: 0 0 12px 0; font-size: 0.875rem; color: var(--text-muted); line-height: 1.4; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; height: 3.6em;">{desc}</p>
        <div style="border-top: 1px solid var(--card-border); padding-top: 8px; margin-top: 8px; display: flex; justify-content: space-between; align-items: center;">
            <span style="font-size: 0.75rem; color: var(--text-muted);">📅 <b>{due_date}</b></span>
            <span style="font-size: 0.75rem; font-weight: 700; color: {priority_color};">⚡ {priority}</span>
        </div>
    </div>
    """
    return html
