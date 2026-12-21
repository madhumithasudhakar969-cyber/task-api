
# Task Manager (Python)

## T1: Modular utility
Tasks add, list, complete panna:
```
python main.py
```

## T2: FastAPI REST service
Install:
```
python -m pip install "fastapi[standard]"
```
Run:
```
python -m fastapi dev api.py
```
Test: http://127.0.0.1:8000/docs

- GET /tasks
- POST /tasks
- PUT /tasks/{task_id}/complete
## T3: SQLite database
Tasks `tasks.db` (SQLite) file-la save aagum.
`task_manager.py` table-a automatic-a create pannum.
CLI and API rendum adhe database use pannum.

## T4: External API
`python external_api.py` run pannaa, JSONPlaceholder API-lendhu
3 sample tasks eduthu database-la add pannum.
Timeout and HTTP error handling irukku.
## T5: Task Completion API

- Created a task using POST /tasks.
- Retrieved tasks using GET /tasks.
- Completed a task using PUT /tasks/{task_id}/complete.
- Tested API using FastAPI Swagger UI.
- Received 200 OK response.
- Task completed successfully.
## Run locally
pip install -r requirements.txt
uvicorn api:app --reload

## Run with Docker
docker build -t task-api .
docker run -p 8000:8000 task-api

## Run tests
pip install pytest httpx
python -m pytest -v

## Auth
Send header: X-API-Key

## Internal Automation API (P01)

A FastAPI service for internal workflows: task tracking and team updates.

### Endpoints (all need the X-API-Key header)

| Method | Path | What it does |
|--------|------|--------------|
| GET | /tasks | List all tasks |
| POST | /tasks | Create a task |
| PUT | /tasks/{task_id}/complete | Mark a task as complete |
| DELETE | /tasks/{task_id} | Delete a task |
| GET | /updates | List team updates |
| POST | /updates | Add a team update (member, message) |

### Run tests

    python -m pytest -v

    ## Internship Tasks (26T-M2-PY)

| Task | What | Files |
|---|---|---|
| T1 | Modular utility | task_manager.py, main.py |
| T2 | FastAPI REST service | api.py |
| T3 | SQLite database | task_manager.py |
| T4 | External API | external_api.py |
| T5 | Auth, logging, error handling, config | api.py, config.py |
| T6 | Docker, tests, deploy | Dockerfile, test_api.py |

**Project P01:** Internal Automation API (/updates, DELETE /tasks)

**Live demo:** https://task-api-z93g.onrender.com/docs
