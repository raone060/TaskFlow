# TaskFlow API

A beginner-friendly Task Management REST API built with **FastAPI** and **Pydantic**. It supports creating, listing, viewing, updating, patching, and deleting tasks, with automatic request validation and interactive API docs.

## Features

- Full CRUD operations for tasks (`POST`, `GET`, `PUT`, `PATCH`, `DELETE`)
- Request and response validation with Pydantic models
- Automatic interactive documentation (Swagger UI and ReDoc)
- Health check endpoint for monitoring
- Automated tests with pytest and FastAPI's `TestClient`

> **Note:** Tasks are stored in memory. Data is lost when the server restarts, and the app is designed to run as a single process.

## Tech Stack

- [Python](https://www.python.org/) 3.10+
- [FastAPI](https://fastapi.tiangolo.com/) for the web framework
- [Pydantic](https://docs.pydantic.dev/) for data models and validation
- [Uvicorn](https://www.uvicorn.org/) as the ASGI server
- [pytest](https://docs.pytest.org/) for testing

## Project Structure

```text
TaskFlow/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app, root and health routes
│   ├── models/
│   │   └── task.py             # Pydantic models (TaskCreate, Task, TaskUpdate, TaskPatch)
│   ├── routes/
│   │   └── tasks.py            # /tasks endpoints
│   └── services/
│       └── task_service.py     # In-memory task storage and business logic
├── tests/
│   ├── __init__.py
│   └── test_tasks.py           # API tests
├── requirements.txt            # Pinned Python dependencies
└── README.md
```

## Prerequisites

- Python 3.10 or newer
- A terminal:
  - **macOS:** Terminal or iTerm2
  - **Windows:** PowerShell (recommended) or Command Prompt

Check your Python version:

```bash
python3 --version     # macOS
```

```powershell
py --version          # Windows
```

## Getting Started

### macOS

Run these commands from the project root (`TaskFlow/`):

```bash
# 1. Create a virtual environment
python3 -m venv .venv

# 2. Activate it
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the development server
uvicorn app.main:app --reload

# 5. Run the tests (in a second terminal, after activating the venv)
pytest

# 6. Lists each test with its result
pytest -v
```

### Windows (PowerShell)

Run these commands from the project root (`TaskFlow\`):

```powershell
# 1. Create a virtual environment
py -m venv .venv

# 2. Activate it
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
python -m pip install -r requirements.txt

# 4. Start the development server
python -m uvicorn app.main:app --reload

# 5. Run the tests (in a second terminal, after activating the venv)
python -m pytest
```

> **Windows tip:** If activation fails with a message about running scripts being disabled, allow local scripts for your user account once:
>
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

### Windows (Command Prompt)

```bat
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
python -m pytest
```

### Quick Reference

| Task | macOS | Windows (PowerShell) |
| --- | --- | --- |
| Create venv | `python3 -m venv .venv` | `py -m venv .venv` |
| Activate venv | `source .venv/bin/activate` | `.\.venv\Scripts\Activate.ps1` |
| Deactivate venv | `deactivate` | `deactivate` |
| Install dependencies | `pip install -r requirements.txt` | `python -m pip install -r requirements.txt` |
| Run dev server | `uvicorn app.main:app --reload` | `python -m uvicorn app.main:app --reload` |
| Run tests | `pytest` | `python -m pytest` |
| Stop server | `Ctrl + C` | `Ctrl + C` |
| Check active Python | `python -c "import sys; print(sys.executable)"` | `python -c "import sys; print(sys.executable)"` |

### Verify the Python Interpreter

Use this command to confirm which Python interpreter is running. It prints the full path to the executable, which is useful for checking that your virtual environment is active before installing packages or running tests.

**macOS:**

```bash
python -c "import sys; print(sys.executable)"
```

Expected output when the venv is active:

```text
/Users/<your-name>/Developer/DevOps/TaskFlow/.venv/bin/python
```

**Windows (PowerShell or Command Prompt):**

```powershell
python -c "import sys; print(sys.executable)"
```

Expected output when the venv is active:

```text
C:\Users\<your-name>\Developer\DevOps\TaskFlow\.venv\Scripts\python.exe
```

If the path points to a system-wide Python (for example `/usr/bin/python3` or `C:\Program Files\...`) instead of `.venv`, the virtual environment is not active. Activate it with the commands in [Getting Started](#getting-started) and run the check again.

## Running the API

Once the server is running, open these URLs in your browser:

| URL | Description |
| --- | --- |
| http://127.0.0.1:8000 | Welcome message |
| http://127.0.0.1:8000/docs | Interactive Swagger UI (try endpoints here) |
| http://127.0.0.1:8000/redoc | ReDoc documentation |
| http://127.0.0.1:8000/health | Health check |

The default address is `http://127.0.0.1:8000`. To use a different port, add `--port`, for example `uvicorn app.main:app --reload --port 8080`.

## API Endpoints

Base path for tasks: `/tasks`

| Method | Endpoint | Description | Success Status |
| --- | --- | --- | --- |
| `GET` | `/` | Welcome message | `200 OK` |
| `GET` | `/health` | Health check | `200 OK` |
| `POST` | `/tasks` | Create a task | `201 Created` |
| `GET` | `/tasks` | List all tasks | `200 OK` |
| `GET` | `/tasks/{task_id}` | Get a task by ID | `200 OK` |
| `PUT` | `/tasks/{task_id}` | Replace a task (all fields required) | `200 OK` |
| `PATCH` | `/tasks/{task_id}` | Update only the fields you send | `200 OK` |
| `DELETE` | `/tasks/{task_id}` | Delete a task | `204 No Content` |

### Task Fields

| Field | Type | Rules |
| --- | --- | --- |
| `id` | integer | Assigned by the server |
| `title` | string | Required when creating or replacing; 1–100 characters |
| `description` | string | Optional when creating (defaults to `""`); required when replacing |
| `completed` | boolean | Defaults to `false`; required when replacing |

### Example Requests

**macOS / Linux (curl):**

```bash
# Create a task
curl -X POST http://127.0.0.1:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn FastAPI", "description": "Practice CRUD endpoints"}'

# List all tasks
curl http://127.0.0.1:8000/tasks

# Mark task 1 as completed
curl -X PATCH http://127.0.0.1:8000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Delete task 1
curl -X DELETE http://127.0.0.1:8000/tasks/1
```

**Windows (PowerShell):**

```powershell
# Create a task
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/tasks `
  -ContentType "application/json" `
  -Body '{"title": "Learn FastAPI", "description": "Practice CRUD endpoints"}'

# List all tasks
Invoke-RestMethod -Uri http://127.0.0.1:8000/tasks

# Mark task 1 as completed
Invoke-RestMethod -Method Patch -Uri http://127.0.0.1:8000/tasks/1 `
  -ContentType "application/json" `
  -Body '{"completed": true}'

# Delete task 1
Invoke-RestMethod -Method Delete -Uri http://127.0.0.1:8000/tasks/1
```

> The Swagger UI at `/docs` is the easiest way to try every endpoint on either operating system.

### Error Responses

| Status | When |
| --- | --- |
| `404 Not Found` | The task ID does not exist (`{"detail": "Task not found"}`) |
| `422 Unprocessable Entity` | Validation fails, such as an empty title, a title over 100 characters, or a `null` value in a `PATCH` request |

## Running Tests

The test suite covers the health check and every task endpoint, including validation and not-found cases.

```bash
# macOS
pytest

# Windows (PowerShell)
python -m pytest
```

For more detail on each test:

```bash
pytest -v          # macOS
python -m pytest -v  # Windows
```

## Troubleshooting

| Problem | Solution |
| --- | --- |
| `command not found: python3` (macOS) | Install Python from [python.org](https://www.python.org/downloads/) or with Homebrew: `brew install python` |
| `py` is not recognized (Windows) | Install Python from [python.org](https://www.python.org/downloads/windows/) and tick **Add python.exe to PATH** |
| Activation script is blocked (Windows) | Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once |
| `uvicorn: command not found` or `No module named uvicorn` | Activate the virtual environment first, then reinstall with `pip install -r requirements.txt` |
| `Address already in use` | Another process is using port 8000. Stop it, or start on another port with `--port 8001` |
| Tasks disappeared after restarting the server | Expected behavior: tasks are stored in memory and are not persisted |

## Notes for Contributors

- Keep the virtual environment (`.venv/`) out of version control. Each developer should create their own.
- Business logic lives in `app/services/`, route handlers in `app/routes/`, and data shapes in `app/models/`.
- When you add a dependency, install it in the venv and update `requirements.txt` (for example with `pip freeze > requirements.txt`).
