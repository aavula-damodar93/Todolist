import uuid
from datetime import datetime, date, timedelta
from typing import List, Dict, Any
from dateutil import parser

def generate_uuid() -> str:
    """Generates a unique UUID4 string."""
    return str(uuid.uuid4())

def parse_date(date_str: Any) -> Any:
    """Safely parse a date string or object to a datetime.date object."""
    if not date_str:
        return None
    if isinstance(date_str, (date, datetime)):
        return date_str if isinstance(date_str, date) else date_str.date()
    try:
        return parser.parse(str(date_str)).date()
    except (ValueError, TypeError):
        return None

def filter_tasks(
    tasks: List[Dict[str, Any]], 
    search_query: str = "", 
    status_filter: str = "All",
    time_filter: str = "All",
    priority_filter: str = "All",
    category_filter: str = "All"
) -> List[Dict[str, Any]]:
    """
    Applies filters and search query to a list of tasks.
    """
    filtered = []
    today = date.today()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)

    for task in tasks:
        # 1. Search Query (Title, Category, Priority, Status)
        if search_query:
            query = search_query.lower().strip()
            title = task.get("title", "").lower()
            category = task.get("category", "").lower()
            priority = task.get("priority", "").lower()
            status = task.get("status", "").lower()
            if query not in title and query not in category and query not in priority and query not in status:
                continue

        # 2. Status Filter
        if status_filter != "All" and task.get("status") != status_filter:
            continue

        # 3. Category Filter
        if category_filter != "All" and task.get("category") != category_filter:
            continue

        # 4. Priority Filter
        if priority_filter != "All" and task.get("priority") != priority_filter:
            continue

        # 5. Time Filter (Today, This Week)
        if time_filter != "All":
            due_date = parse_date(task.get("due_date"))
            if not due_date:
                continue  # Skip tasks with no due date if filtering by time
            
            if time_filter == "Today" and due_date != today:
                continue
            elif time_filter == "This Week" and not (start_of_week <= due_date <= end_of_week):
                continue

        filtered.append(task)
    return filtered

def sort_tasks(tasks: List[Dict[str, Any]], sort_by: str) -> List[Dict[str, Any]]:
    """
    Sorts a list of tasks based on the given sort parameter:
    - Newest (created_at desc)
    - Oldest (created_at asc)
    - Priority (High -> Medium -> Low)
    - Deadline (due_date asc, items without deadline last)
    - Alphabetical (title asc)
    """
    priority_weights = {"High": 3, "Medium": 2, "Low": 1}

    def get_priority_weight(task: Dict[str, Any]) -> int:
        return priority_weights.get(task.get("priority", "Low"), 0)

    def get_created_at(task: Dict[str, Any]) -> datetime:
        created_str = task.get("created_at")
        try:
            return parser.parse(created_str) if created_str else datetime.min
        except Exception:
            return datetime.min

    def get_due_date(task: Dict[str, Any]) -> date:
        due_parsed = parse_date(task.get("due_date"))
        return due_parsed if due_parsed else date.max

    if sort_by == "Newest":
        return sorted(tasks, key=get_created_at, reverse=True)
    elif sort_by == "Oldest":
        return sorted(tasks, key=get_created_at)
    elif sort_by == "Priority":
        return sorted(tasks, key=get_priority_weight, reverse=True)
    elif sort_by == "Deadline":
        return sorted(tasks, key=get_due_date)
    elif sort_by == "Alphabetical":
        return sorted(tasks, key=lambda t: t.get("title", "").lower())
    else:
        return tasks
