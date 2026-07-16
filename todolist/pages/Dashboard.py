import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, date, timedelta
from typing import List, Dict, Any

from utils.database import read_json, TASKS_FILE, HISTORY_FILE
from utils.helper import parse_date
from components.navbar import render_navbar
from components.cards import render_metric_card
from components.footer import render_footer

def get_dashboard_data(username: str) -> Dict[str, Any]:
    """
    Reads tasks and history files, and filters them for the current user.
    """
    all_tasks = read_json(TASKS_FILE)
    all_history = read_json(HISTORY_FILE)
    
    # Filter by user
    user_tasks = [t for t in all_tasks if t.get("username") == username]
    user_history = [t for t in all_history if t.get("username") == username]
    
    pending_tasks = [t for t in user_tasks if t.get("status") == "Pending"]
    completed_tasks = [t for t in user_tasks if t.get("status") == "Completed"]
    
    total_active = len(user_tasks)
    total_deleted = len(user_history)
    
    # Completion Percentage
    completion_rate = int((len(completed_tasks) / total_active) * 100) if total_active > 0 else 0
    
    # Today's Tasks
    today = date.today()
    today_tasks = [t for t in user_tasks if parse_date(t.get("due_date")) == today]
    
    return {
        "tasks": user_tasks,
        "history": user_history,
        "total": total_active,
        "pending": len(pending_tasks),
        "completed": len(completed_tasks),
        "deleted": total_deleted,
        "completion_rate": completion_rate,
        "today_count": len(today_tasks),
        "today_tasks": today_tasks
    }

def draw_visualizations(user_tasks: List[Dict[str, Any]]) -> None:
    """
    Renders Plotly charts for Category and Priority distributions.
    """
    if not user_tasks:
        st.info("💡 Add some tasks to view analytics.")
        return

    df = pd.DataFrame(user_tasks)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Category Pie Chart
        st.markdown("<h4 style='font-size:1.1rem; font-weight:600; margin-bottom:10px;'>Task Categories</h4>", unsafe_allow_html=True)
        cat_counts = df["category"].value_counts().reset_index()
        cat_counts.columns = ["Category", "Count"]
        
        fig_pie = px.pie(
            cat_counts, 
            values="Count", 
            names="Category",
            color_discrete_sequence=["#2563EB", "#3B82F6", "#60A5FA", "#93C5FD", "#BFDBFE"],
            hole=0.4
        )
        fig_pie.update_layout(
            margin=dict(t=10, b=10, l=10, r=10),
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=-0.2, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with col2:
        # Priority Bar Chart
        st.markdown("<h4 style='font-size:1.1rem; font-weight:600; margin-bottom:10px;'>Task Priorities</h4>", unsafe_allow_html=True)
        priority_order = ["High", "Medium", "Low"]
        df["priority"] = pd.Categorical(df["priority"], categories=priority_order, ordered=True)
        pri_counts = df["priority"].value_counts().reindex(priority_order).fillna(0).reset_index()
        pri_counts.columns = ["Priority", "Count"]
        
        fig_bar = px.bar(
            pri_counts, 
            x="Priority", 
            y="Count",
            color="Priority",
            color_discrete_map={"High": "#EF4444", "Medium": "#F59E0B", "Low": "#10B981"}
        )
        fig_bar.update_layout(
            margin=dict(t=10, b=10, l=10, r=10),
            height=250,
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            showlegend=False,
            xaxis=dict(title=""),
            yaxis=dict(title="Count", tickformat=",d")
        )
        st.plotly_chart(fig_bar, use_container_width=True)

def render_recent_activity(data: Dict[str, Any]) -> None:
    """
    Renders a dynamic timeline log of recent tasks activity.
    """
    st.markdown("<h4 style='font-size:1.1rem; font-weight:600; margin-bottom:10px;'>Recent Activity</h4>", unsafe_allow_html=True)
    
    # Collate activities:
    # 1. Created tasks (sorted by created_at desc)
    # 2. Deleted tasks (from history.json, sorted by deleted_at desc)
    activities = []
    
    for t in data["tasks"]:
        if t.get("created_at"):
            activities.append({
                "type": "Created",
                "title": t["title"],
                "time": t["created_at"],
                "icon": "🆕"
            })
        if t.get("status") == "Completed" and t.get("updated_at"):
            activities.append({
                "type": "Completed",
                "title": t["title"],
                "time": t["updated_at"],
                "icon": "✅"
            })
            
    for t in data["history"]:
        if t.get("deleted_at"):
            activities.append({
                "type": "Deleted",
                "title": t["title"],
                "time": t["deleted_at"],
                "icon": "🗑️"
            })
            
    # Sort activities by datetime
    def parse_iso(time_str: str):
        try:
            return datetime.fromisoformat(time_str)
        except Exception:
            return datetime.min
            
    activities = sorted(activities, key=lambda a: parse_iso(a["time"]), reverse=True)[:5]
    
    if not activities:
        st.write("No recent activities recorded yet.")
        return
        
    for act in activities:
        try:
            # Format time beautifully
            dt = datetime.fromisoformat(act["time"])
            time_display = dt.strftime("%b %d, %H:%M")
        except Exception:
            time_display = "Recent"
            
        st.markdown(
            f"""
            <div class="taskflow-activity-card">
                <span style="margin-right: 8px;">{act['icon']}</span>
                <strong>Task {act['type']}:</strong> "{act['title']}" 
                <span style="float: right; color: var(--text-muted); font-size: 0.75rem;">{time_display}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

def main() -> None:
    # Double check login
    if not st.session_state.get("logged_in"):
        st.warning("Please sign in to access your dashboard.")
        st.button("Go to Login", on_click=lambda: st.session_state.update({"auth_page": "login"}))
        return

    user = st.session_state.user
    render_navbar("SaaS Dashboard")
    
    # Fetch user data
    data = get_dashboard_data(user["username"])
    
    # Row 1: Metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        render_metric_card("Total Tasks", data["total"], "📊", "var(--primary)")
    with col2:
        render_metric_card("Pending Tasks", data["pending"], "⏳", "var(--p-medium)")
    with col3:
        render_metric_card("Completed", data["completed"], "✅", "var(--p-low)")
    with col4:
        render_metric_card("Deleted", data["deleted"], "🗑️", "var(--p-high)")
    with col5:
        render_metric_card("Completion %", f"{data['completion_rate']}%", "📈", "var(--primary-light)")
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Progress Bar
    st.markdown(f"**Overall Completion Progress: {data['completion_rate']}%**")
    st.progress(data["completion_rate"] / 100.0)
    
    st.markdown("<br><hr style='border-color: #E2E8F0;'><br>", unsafe_allow_html=True)
    
    # Row 2: Analytics & Recent Activity
    col_left, col_right = st.columns([3, 2])
    
    with col_left:
        draw_visualizations(data["tasks"])
        
    with col_right:
        render_recent_activity(data)
        
    st.markdown("<br><hr style='border-color: #E2E8F0;'><br>", unsafe_allow_html=True)
    
    # Row 3: Upcoming Deadlines & Recent Tasks Table
    col_bottom_left, col_bottom_right = st.columns([2, 3])
    
    with col_bottom_left:
        st.markdown("<h4 style='font-size:1.1rem; font-weight:600; margin-bottom:10px;'>Upcoming Deadlines</h4>", unsafe_allow_html=True)
        today = date.today()
        upcoming_tasks = []
        for t in data["tasks"]:
            if t.get("status") == "Pending":
                due = parse_date(t.get("due_date"))
                if due and today <= due <= today + timedelta(days=5):
                    upcoming_tasks.append(t)
                    
        upcoming_tasks = sorted(upcoming_tasks, key=lambda t: parse_date(t.get("due_date")) or date.max)[:5]
        
        if not upcoming_tasks:
            st.success("🎉 No pressing deadlines in the next 5 days!")
        else:
            for ut in upcoming_tasks:
                due_dt = parse_date(ut.get("due_date"))
                days_left = (due_dt - today).days if due_dt else 0
                days_label = "Today" if days_left == 0 else "Tomorrow" if days_left == 1 else f"In {days_left} days"
                priority_color = "#EF4444" if ut.get("priority") == "High" else "#F59E0B" if ut.get("priority") == "Medium" else "#10B981"
                
                st.markdown(
                    f"""
                    <div class="taskflow-deadline-card">
                        <div>
                            <div style="font-weight: 600; font-size: 0.85rem; color: var(--text-main);">{ut['title']}</div>
                            <span style="font-size: 0.75rem; color: var(--p-high); font-weight: 600;">⏰ Due: {days_label} ({ut['due_date']})</span>
                        </div>
                        <span style="font-size: 0.75rem; font-weight: 700; color: {priority_color};">⚡ {ut['priority']}</span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                
    with col_bottom_right:
        st.markdown("<h4 style='font-size:1.1rem; font-weight:600; margin-bottom:10px;'>Recent Active Tasks Table</h4>", unsafe_allow_html=True)
        if not data["tasks"]:
            st.write("No active tasks available.")
        else:
            # Prepare clean dataframe for tabular display
            tasks_list = []
            for t in sorted(data["tasks"], key=lambda k: k.get("created_at", ""), reverse=True)[:5]:
                tasks_list.append({
                    "Title": t.get("title"),
                    "Category": t.get("category"),
                    "Priority": t.get("priority"),
                    "Status": t.get("status"),
                    "Due Date": t.get("due_date")
                })
            df_recent = pd.DataFrame(tasks_list)
            st.dataframe(df_recent, use_container_width=True, hide_index=True)
            
    render_footer()

if __name__ == "__main__":
    main()
