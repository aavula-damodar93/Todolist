import streamlit as st
from datetime import datetime
from typing import List, Dict, Any

from utils.database import read_json, write_json, TASKS_FILE, HISTORY_FILE
from utils.helper import filter_tasks, sort_tasks, parse_date
from components.navbar import render_navbar
from components.footer import render_footer

def restore_task(task_id: str) -> None:
    """Moves a task from history.json back to tasks.json and sets deleted_at to None."""
    history = read_json(HISTORY_FILE)
    tasks = read_json(TASKS_FILE)
    
    target_task = None
    remaining_history = []
    
    for task in history:
        if task.get("id") == task_id:
            target_task = task
        else:
            remaining_history.append(task)
            
    if target_task:
        target_task["deleted_at"] = None
        target_task["updated_at"] = datetime.now().isoformat()
        tasks.append(target_task)
        write_json(HISTORY_FILE, remaining_history)
        write_json(TASKS_FILE, tasks)
        st.toast("↩️ Task restored to active board!", icon="↩️")

def permanent_delete_task(task_id: str) -> None:
    """Permanently deletes a task from history.json."""
    history = read_json(HISTORY_FILE)
    remaining_history = [t for t in history if t.get("id") != task_id]
    write_json(HISTORY_FILE, remaining_history)
    st.toast("🔥 Task permanently deleted!", icon="🔥")

def main() -> None:
    if not st.session_state.get("logged_in"):
        st.warning("Please sign in to access History.")
        return

    username = st.session_state.user["username"]
    render_navbar("Archived History")
    
    st.markdown("<p style='color: #64748B;'>View and manage your deleted tasks. Restored items will return to the active tasks board.</p>", unsafe_allow_html=True)
    
    # ------------------ SEARCH & FILTER CONTROLS ------------------
    col_search, col_priority, col_category = st.columns([3, 1, 1])
    with col_search:
        search_query = st.text_input("Search Trash", placeholder="Search by title/cat/priority...")
    with col_priority:
        priority_filter = st.selectbox("Priority Filter", ["All", "High", "Medium", "Low"])
    with col_category:
        category_filter = st.selectbox("Category Filter", ["All", "Personal", "Work", "Study", "Others"])
        
    # Read history entries
    all_history = read_json(HISTORY_FILE)
    user_history = [t for t in all_history if t.get("username") == username]
    
    # Filter
    filtered_history = filter_tasks(
        user_history,
        search_query=search_query,
        status_filter="All", # Status doesn't matter much for history
        time_filter="All",
        priority_filter=priority_filter,
        category_filter=category_filter
    )
    
    # Sort history by deleted_at descending (newest deleted first)
    def get_deleted_at(task: Dict[str, Any]) -> str:
        return task.get("deleted_at") or ""
    
    sorted_history = sorted(filtered_history, key=get_deleted_at, reverse=True)
    
    # ------------------ PAGINATION ------------------
    items_per_page = 5
    total_items = len(sorted_history)
    total_pages = max(1, (total_items + items_per_page - 1) // items_per_page)
    
    # Use session state to track page
    if "history_page_num" not in st.session_state:
        st.session_state["history_page_num"] = 1
        
    # Boundary correction
    if st.session_state["history_page_num"] > total_pages:
        st.session_state["history_page_num"] = total_pages
    if st.session_state["history_page_num"] < 1:
        st.session_state["history_page_num"] = 1
        
    page_num = st.session_state["history_page_num"]
    
    # Render pagination row
    col_page_left, col_page_mid, col_page_right = st.columns([1, 4, 1])
    with col_page_left:
        if st.button("⬅️ Previous", disabled=(page_num <= 1), use_container_width=True):
            st.session_state["history_page_num"] -= 1
            st.rerun()
    with col_page_mid:
        st.markdown(
            f"<div style='text-align: center; line-height: 2.2rem; font-weight: 500;'>"
            f"Page {page_num} of {total_pages} ({total_items} items)"
            f"</div>",
            unsafe_allow_html=True
        )
    with col_page_right:
        if st.button("Next ➡️", disabled=(page_num >= total_pages), use_container_width=True):
            st.session_state["history_page_num"] += 1
            st.rerun()
            
    st.markdown("---")
    
    # ------------------ DISPLAY DELETED TASKS ------------------
    if not sorted_history:
        st.success("✨ Your trash folder is empty!")
    else:
        start_idx = (page_num - 1) * items_per_page
        end_idx = start_idx + items_per_page
        page_items = sorted_history[start_idx:end_idx]
        
        for task in page_items:
            task_id = task["id"]
            
            # Format dates beautifully
            try:
                created_dt = datetime.fromisoformat(task.get("created_at", ""))
                created_str = created_dt.strftime("%Y-%m-%d %H:%M")
            except Exception:
                created_str = task.get("created_at", "N/A")
                
            try:
                deleted_dt = datetime.fromisoformat(task.get("deleted_at", ""))
                deleted_str = deleted_dt.strftime("%Y-%m-%d %H:%M")
            except Exception:
                deleted_str = task.get("deleted_at", "N/A")
                
            priority_color = "#EF4444" if task.get("priority") == "High" else "#F59E0B" if task.get("priority") == "Medium" else "#10B981"
            
            # Render a neat custom table row card
            st.markdown(
                f"""
                <div style="background-color: #FFFFFF; border: 1px solid #E2E8F0; border-left: 5px solid {priority_color}; border-radius: 8px; padding: 1rem; margin-bottom: 0.75rem; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
                    <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 6px;">
                        <h4 style="margin: 0; font-size: 1rem; font-weight: 600; color: #1E293B;">{task.get('title')}</h4>
                        <span style="font-size: 0.75rem; font-weight: 600; color: #475569; background-color: #F1F5F9; padding: 2px 8px; border-radius: 4px;">{task.get('category')}</span>
                    </div>
                    <p style="margin: 0 0 10px 0; font-size: 0.85rem; color: #64748B;">{task.get('description')}</p>
                    <div style="display: flex; justify-content: space-between; font-size: 0.75rem; color: #94A3B8; border-top: 1px dashed #F1F5F9; padding-top: 6px;">
                        <span>📅 Created: <b>{created_str}</b></span>
                        <span>🗑️ Deleted: <b style="color: #EF4444;">{deleted_str}</b></span>
                        <span style="color: {priority_color}; font-weight: 600;">⚡ {task.get('priority')} Priority</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )
            
            # Action Buttons
            btn_col1, btn_col2, _ = st.columns([1, 1, 3])
            with btn_col1:
                st.button("↩️ Restore", key=f"restore_{task_id}", on_click=restore_task, args=(task_id,), use_container_width=True)
            with btn_col2:
                st.button("🔥 Delete", key=f"perm_del_{task_id}", on_click=permanent_delete_task, args=(task_id,), use_container_width=True)
                
            st.markdown("<div style='margin-bottom: 1.5rem;'></div>", unsafe_allow_html=True)
            
    render_footer()

if __name__ == "__main__":
    main()
