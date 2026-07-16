import streamlit as st
from datetime import datetime, date
from utils.database import read_json, write_json, TASKS_FILE, HISTORY_FILE
from utils.helper import generate_uuid, filter_tasks, sort_tasks, parse_date
from components.navbar import render_navbar
from components.cards import render_task_card_html
from components.footer import render_footer

def create_task(username: str, title: str, description: str, priority: str, category: str, due_date: date) -> None:
    """Creates a new task and appends it to tasks.json."""
    tasks = read_json(TASKS_FILE)
    new_task = {
        "id": generate_uuid(),
        "username": username,
        "title": title.strip(),
        "description": description.strip(),
        "priority": priority,
        "category": category,
        "status": "Pending",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
        "deleted_at": None,
        "due_date": str(due_date)
    }
    tasks.append(new_task)
    write_json(TASKS_FILE, tasks)
    st.toast("🆕 Task created successfully!", icon="🚀")

def update_task(task_id: str, title: str, description: str, priority: str, category: str, due_date: date, status: str) -> None:
    """Updates an existing task in tasks.json."""
    tasks = read_json(TASKS_FILE)
    for task in tasks:
        if task.get("id") == task_id:
            task["title"] = title.strip()
            task["description"] = description.strip()
            task["priority"] = priority
            task["category"] = category
            task["due_date"] = str(due_date)
            task["status"] = status
            task["updated_at"] = datetime.now().isoformat()
            break
    write_json(TASKS_FILE, tasks)
    st.toast("🔄 Task updated successfully!", icon="📝")

def delete_task(task_id: str) -> None:
    """Soft deletes a task by moving it to history.json and removing it from tasks.json."""
    tasks = read_json(TASKS_FILE)
    history = read_json(HISTORY_FILE)
    
    target_task = None
    remaining_tasks = []
    
    for task in tasks:
        if task.get("id") == task_id:
            target_task = task
        else:
            remaining_tasks.append(task)
            
    if target_task:
        target_task["deleted_at"] = datetime.now().isoformat()
        target_task["updated_at"] = datetime.now().isoformat()
        history.append(target_task)
        write_json(TASKS_FILE, remaining_tasks)
        write_json(HISTORY_FILE, history)
        st.toast("🗑️ Task moved to History", icon="🗑️")

def toggle_task_status(task_id: str) -> None:
    """Toggles task status between Completed and Pending."""
    tasks = read_json(TASKS_FILE)
    for task in tasks:
        if task.get("id") == task_id:
            task["status"] = "Completed" if task.get("status") == "Pending" else "Pending"
            task["updated_at"] = datetime.now().isoformat()
            break
    write_json(TASKS_FILE, tasks)
    st.toast("⚡ Task status updated!", icon="💼")

def main() -> None:
    if not st.session_state.get("logged_in"):
        st.warning("Please sign in to access My Tasks.")
        return

    username = st.session_state.user["username"]
    render_navbar("My Tasks")
    
    # ------------------ CREATING / EDITING TASK SECTION ------------------
    # Check if we are currently editing a task
    editing_id = st.session_state.get("editing_task_id", None)
    
    if editing_id:
        # Load task data
        all_tasks = read_json(TASKS_FILE)
        editing_task = next((t for t in all_tasks if t.get("id") == editing_id), None)
        
        if editing_task:
            st.markdown("### ✏️ Edit Task")
            with st.form("edit_task_form"):
                edit_title = st.text_input("Task Title", value=editing_task.get("title", ""))
                edit_desc = st.text_area("Description", value=editing_task.get("description", ""))
                
                c1, c2, c3, c4 = st.columns(4)
                with c1:
                    edit_priority = st.selectbox("Priority", ["Low", "Medium", "High"], index=["Low", "Medium", "High"].index(editing_task.get("priority", "Low")))
                with c2:
                    edit_category = st.selectbox("Category", ["Personal", "Work", "Study", "Others"], index=["Personal", "Work", "Study", "Others"].index(editing_task.get("category", "Personal")))
                with c3:
                    parsed_due = parse_date(editing_task.get("due_date"))
                    edit_due = st.date_input("Due Date", value=parsed_due if parsed_due else date.today())
                with c4:
                    edit_status = st.selectbox("Status", ["Pending", "Completed"], index=["Pending", "Completed"].index(editing_task.get("status", "Pending")))
                    
                col_btn1, col_btn2 = st.columns(2)
                with col_btn1:
                    submit_update = st.form_submit_button("Update Task", use_container_width=True, type="primary")
                with col_btn2:
                    cancel_update = st.form_submit_button("Cancel", use_container_width=True)
                    
                if submit_update:
                    if not edit_title.strip():
                        st.error("Task Title is required.")
                    else:
                        update_task(editing_id, edit_title, edit_desc, edit_priority, edit_category, edit_due, edit_status)
                        st.session_state["editing_task_id"] = None
                        st.rerun()
                if cancel_update:
                    st.session_state["editing_task_id"] = None
                    st.rerun()
    else:
        # Create Task Section (Expander)
        with st.expander("🆕 Create New Task", expanded=False):
            with st.form("create_task_form", clear_on_submit=True):
                title = st.text_input("Task Title", placeholder="Enter task title")
                description = st.text_area("Description", placeholder="Enter details or notes...")
                
                c1, c2, c3 = st.columns(3)
                with c1:
                    priority = st.selectbox("Priority", ["Low", "Medium", "High"])
                with c2:
                    category = st.selectbox("Category", ["Personal", "Work", "Study", "Others"])
                with c3:
                    due_date = st.date_input("Due Date", value=date.today())
                    
                submit_create = st.form_submit_button("Save Task", use_container_width=True, type="primary")
                if submit_create:
                    if not title.strip():
                        st.error("Task Title cannot be empty.")
                    else:
                        create_task(username, title, description, priority, category, due_date)
                        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    
    # ------------------ SEARCH, FILTER & SORT CONTROLS ------------------
    st.markdown("### 🔍 Search and Filters")
    col_search, col_status, col_time, col_priority, col_category, col_sort = st.columns([2, 1, 1, 1, 1, 1])
    
    with col_search:
        search_query = st.text_input("Search", placeholder="Search by title/cat/priority...")
    with col_status:
        status_filter = st.selectbox("Status", ["All", "Pending", "Completed"])
    with col_time:
        time_filter = st.selectbox("Timeframe", ["All", "Today", "This Week"])
    with col_priority:
        priority_filter = st.selectbox("Priority", ["All", "High", "Medium", "Low"])
    with col_category:
        category_filter = st.selectbox("Category", ["All", "Personal", "Work", "Study", "Others"])
    with col_sort:
        sort_by = st.selectbox("Sort By", ["Newest", "Oldest", "Priority", "Deadline", "Alphabetical"])
        
    # Read Active Tasks
    all_tasks = read_json(TASKS_FILE)
    user_tasks = [t for t in all_tasks if t.get("username") == username]
    
    # Apply Filtering & Sorting
    filtered = filter_tasks(
        user_tasks, 
        search_query=search_query, 
        status_filter=status_filter, 
        time_filter=time_filter, 
        priority_filter=priority_filter,
        category_filter=category_filter
    )
    sorted_tasks = sort_tasks(filtered, sort_by)
    
    # ------------------ DISPLAY TASKS IN GRID ------------------
    st.markdown("---")
    if not sorted_tasks:
        st.info("☘️ No tasks match the current search filters.")
    else:
        # Lay out tasks in grid (2 tasks per row)
        cols_per_row = 2
        for idx in range(0, len(sorted_tasks), cols_per_row):
            row_tasks = sorted_tasks[idx:idx + cols_per_row]
            cols = st.columns(cols_per_row)
            
            for col, task in zip(cols, row_tasks):
                task_id = task["id"]
                with col:
                    # Render the HTML card representation
                    st.markdown(render_task_card_html(task), unsafe_allow_html=True)
                    
                    # Renders control buttons inside Streamlit columns directly below card
                    btn_col1, btn_col2, btn_col3 = st.columns(3)
                    with btn_col1:
                        lbl = "↩️ Pending" if task.get("status") == "Completed" else "✅ Complete"
                        st.button(lbl, key=f"status_{task_id}", on_click=toggle_task_status, args=(task_id,), use_container_width=True)
                    with btn_col2:
                        st.button("✏️ Edit", key=f"edit_{task_id}", on_click=lambda tid=task_id: st.session_state.update({"editing_task_id": tid}), use_container_width=True)
                    with btn_col3:
                        st.button("🗑️ Delete", key=f"delete_{task_id}", on_click=delete_task, args=(task_id,), use_container_width=True)
                    
                    # Spacing
                    st.markdown("<div style='margin-bottom: 2rem;'></div>", unsafe_allow_html=True)
                    
    render_footer()

if __name__ == "__main__":
    main()
