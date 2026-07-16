# TaskFlow Pro

TaskFlow Pro is a production-quality, responsive, and professionally designed To-Do List Management System. It is built as a SaaS dashboard utilizing Python, Streamlit, Plotly, and a secure JSON Database layer.

---

## Project Overview

TaskFlow Pro provides standard SaaS-grade personal task management. The layout offers detailed analytic insights (completion metrics, progress trackers, categories breakdowns, priority logs) and full CRUD support. The application is secured with user-level credentials authentication (bcrypt hashing), protecting resources from unauthorized public access.

---

## Features

- **Authentication**: Fully functional Sign In & Register page definitions. Hashed credentials matching (using `bcrypt` encryption), input validations (complexity rules on passwords, email format matching, and unique checks).
- **SaaS Dashboard**: 
  - Real-time task statistics (Total, Pending, Completed, Deleted, Completion percentage).
  - Progress completion bar.
  - Interactive **Plotly Charts**: Category distributions (Pie Chart) & Priority distributions (Bar Chart).
  - Dynamic **Recent Activity log**.
  - **Upcoming Deadlines alerts** notifying tasks due in the next 5 days.
  - **Recent Tasks** overview table.
- **My Tasks (Task Board)**:
  - Add tasks with title, description, priority (Low, Medium, High), category (Personal, Work, Study, Others), and due date.
  - Interactive task details displayed in styled grid cards with color-coded priority borders.
  - Inline editing of task titles, categories, priorities, due dates, and statuses.
  - Status toggles ("Complete" / "Pending").
  - Advanced search query filtering (title, category, priority, status) and task sorting options (deadline, alphabetical, priority, oldest/newest).
- **Archived History**:
  - Soft-deleting tasks moves them to History instead of immediate database deletion.
  - Pagination system handling.
  - Restore functionality to return items back to active boards.
  - Permanent delete to completely purge records from database.
- **User Profile**:
  - Displays user profile avatar, joined date, and contact email.
  - Displays total, completed, and pending task stats count.
  - Global logout actions.
- **Responsive Theme**: Support for custom primary/accent styling, hover animation effects, and theme variables.

---

## Folder Structure

```
TaskFlow-Pro/
│
├── app.py                  # Main entrance & central view router
├── requirements.txt        # Application library dependencies
├── render.yaml             # Render infrastructure service blueprint
├── README.md               # Documentation guide
│
├── assets/
│   ├── style.css           # Global custom stylesheet
│   └── logo.png            # Application circular tech logo
│
├── auth/
│   ├── login.py            # Login page view
│   ├── register.py         # Registration page view
│   └── auth_utils.py       # Auth state handlers and user registrations
│
├── components/
│   ├── navbar.py           # Header navbar with date & user greets
│   ├── sidebar.py          # Logo & sidebar details header
│   ├── cards.py            # Metric blocks and task card layout generator
│   └── footer.py           # Copyright footer component
│
├── database/
│   ├── users.json          # Database store for users credentials
│   ├── tasks.json          # Database store for active tasks
│   └── history.json        # Database store for trashed tasks
│
└── utils/
    ├── database.py         # Thread-safe JSON reading/writing operations
    ├── helper.py           # Date parsers, filtering algorithms, and sort rules
    ├── validators.py       # Password strength regex checks, uniqueness validations
    └── security.py         # Bcrypt password hashing & checkpw utilities
```

---

## Installation & Run Locally

### 1. Prerequisites
Make sure you have Python 3.10+ installed on your local computer.

### 2. Clone and Setup
1. Extract or clone this folder.
2. Open a terminal and navigate to the project directory:
   ```bash
   cd TaskFlow-Pro
   ```

### 3. Install Dependencies
Install all required libraries using pip:
```bash
pip install -r requirements.txt
```

### 4. Launch Application
Start the Streamlit local web server:
```bash
streamlit run app.py
```
This command automatically opens the app in your browser at `http://localhost:8501`.

---

## Deployment to Render

To deploy this application to [Render](https://render.com/):

1. Commit your codebase to a GitHub or GitLab repository.
2. Log in to Render Dashboard and click **New > Web Service**.
3. Link your Git repository.
4. Render will automatically detect the configuration in `render.yaml`:
   - **Runtime**: `Python`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
5. Click **Deploy Web Service**.

---

## Screenshots

*Screenshots Placeholders*
1. **Glassmorphism Login Screen**: Beautiful blurred overlay login panel.
2. **Dashboard Analytics**: Plotly visualizations showing category and priority distributions.
3. **Task Grid**: Responsive cards with actions buttons for task management.
