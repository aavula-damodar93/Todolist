import json
import os
import threading
from typing import List, Dict, Any

# Define paths to DB files relative to the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USERS_FILE = os.path.join(BASE_DIR, "database", "users.json")
TASKS_FILE = os.path.join(BASE_DIR, "database", "tasks.json")
HISTORY_FILE = os.path.join(BASE_DIR, "database", "history.json")

# A global thread lock for safe read/writes in Streamlit multi-threaded environment
db_lock = threading.Lock()

def ensure_files_exist() -> None:
    """Ensure database folder and JSON files exist with proper default formats."""
    db_dir = os.path.join(BASE_DIR, "database")
    os.makedirs(db_dir, exist_ok=True)
    for file_path in [USERS_FILE, TASKS_FILE, HISTORY_FILE]:
        if not os.path.exists(file_path) or os.path.getsize(file_path) == 0:
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump([], f, indent=4)

def read_json(file_path: str) -> List[Dict[str, Any]]:
    """Reads a JSON file and returns a list of dictionaries with thread safety."""
    ensure_files_exist()
    with db_lock:
        try:
            if not os.path.exists(file_path):
                return []
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError) as e:
            # Fallback to returning empty list if corrupt
            print(f"Error reading JSON from {file_path}: {e}")
            return []

def write_json(file_path: str, data: List[Dict[str, Any]]) -> bool:
    """Writes a list of dictionaries to a JSON file with thread safety."""
    ensure_files_exist()
    with db_lock:
        try:
            # Write to a temp file first then rename to avoid corruption
            temp_path = file_path + ".tmp"
            with open(temp_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, default=str)
            
            if os.path.exists(file_path):
                os.remove(file_path)
            os.rename(temp_path, file_path)
            return True
        except OSError as e:
            print(f"Error writing JSON to {file_path}: {e}")
            return False
