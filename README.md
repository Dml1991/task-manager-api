# Task Manager API

A task management application built with **Python, FastAPI, SQLite, HTML, CSS and JavaScript**.

Manage your daily tasks through a simple web interface connected to a REST API.

## Features

- Create new tasks.
- View all tasks.
- Edit existing tasks.
- Mark tasks as completed.
- Delete tasks with a custom confirmation modal.
- Set task priorities: Low, Medium and High.
- Store tasks persistently using SQLite.
- Protect frontend rendering against XSS attacks.
- Automated testing with Pytest.
- Docker support.

## Screenshots

*Screenshots coming soon.*

## Technologies

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| SQLite | Database |
| HTML5 | Web structure |
| CSS3 | Interface styling |
| JavaScript | Frontend functionality |
| Pytest | Automated testing |
| Docker | Containerization |

## Project Structure

```text
task-manager-api/
├── app/
│   ├── api.py
│   ├── database.py
│   └── main.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── tests/
│   └── test_task.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Installation and Setup

### Requirements

- Python 3.13 or compatible version.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/Dml1991/task-manager-api.git
```

### 2. Navigate to the project folder

```bash
cd task-manager-api
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
uvicorn app.api:app --reload
```

Open the application in your browser:

http://127.0.0.1:8000/

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api` | API welcome message |
| GET | `/tasks` | Retrieve all tasks |
| POST | `/tasks` | Create a task |
| PATCH | `/tasks/{task_id}` | Update a task |
| PUT | `/tasks/{task_id}/complete` | Complete a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

## Running Tests

Run the automated tests with:

```bash
python -m pytest -v
```

**Current test status:** 10 tests passing.

## Docker

Build the Docker image:

```bash
docker build -t task-manager-api .
```

Run the container with persistent storage:

```bash
docker run -d --name task-manager \
  -p 8000:8000 \
  -e DATABASE_PATH=/data/tasks.db \
  -v task-manager-data:/data \
  task-manager-api
```

Open:

http://localhost:8000/

## Project Purpose

This project was developed as part of my journey as a junior software developer.

The main goal was to practise backend development, REST APIs, database integration, frontend development, automated testing and containerization while understanding how the different parts of a web application work together.

## Author

**Dml1991**

GitHub: https://github.com/Dml1991