# Task API

A simple to-do list CRUD API built with Python and FastAPI. Tasks are stored in memory, so changes are lost when the server restarts.

## Requirements

- Python 3.10+

## Install and Run

The commands below are for Git Bash on Windows.

```bash
python -m venv venv
source venv/Scripts/activate
pip install "fastapi[standard]"
fastapi dev main.py
```

The API runs at http://localhost:8000 and Swagger UI is available at http://localhost:8000/docs

## Endpoints

| Method | Path | Description | Status codes |
|---|---|---|---|
| GET | `/` | API information | 200 |
| GET | `/health` | Health check | 200 |
| GET | `/tasks` | List all tasks | 200 |
| GET | `/tasks/{id}` | Get one task | 200, 404 |
| POST | `/tasks` | Create a task | 201, 400 |
| PUT | `/tasks/{task_id}` | Update title and/or done | 200, 400, 404 |
| DELETE | `/tasks/{task_id}` | Delete a task | 204, 404 |

## Example Request

```bash
curl -i http://localhost:8000/tasks/1
```

```
(paste your curl output here)
```

## Swagger UI

![Swagger UI](swagger.png)