<div align="center">

# 📝 Task API

**A simple and clean to-do list REST API built with FastAPI**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Swagger](https://img.shields.io/badge/Docs-Swagger_UI-85EA2D?logo=swagger&logoColor=black)

</div>

---

## ✨ Features

- ✅ Full CRUD: create, read, update and delete tasks
- 🛡️ Input validation with clear JSON error messages
- 📖 Interactive docs with Swagger UI
- ❤️ Health check endpoint

## 🚀 Quick Start

You need **Python 3.10+**. These commands are for Git Bash on Windows.

```bash
python -m venv venv
source venv/Scripts/activate
pip install "fastapi[standard]"
fastapi dev main.py
```

| What | URL |
|---|---|
| API | http://localhost:8000 |
| Swagger UI | http://localhost:8000/docs |

## 🔗 Endpoints

| Method | Path | Description | Status codes |
|---|---|---|---|
| 🔵 GET | `/` | API information | 200 |
| 🔵 GET | `/health` | Health check | 200 |
| 🔵 GET | `/tasks` | List all tasks | 200 |
| 🔵 GET | `/tasks/{id}` | Get one task | 200, 404 |
| 🟢 POST | `/tasks` | Create a task | 201, 400 |
| 🟠 PUT | `/tasks/{task_id}` | Update title and/or done | 200, 400, 404 |
| 🔴 DELETE | `/tasks/{task_id}` | Delete a task | 204, 404 |

## 💻 Example

```bash
curl -i http://localhost:8000/tasks/1
```

```
(paste your curl output here)
```

## 📸 Swagger UI

![Swagger UI](swagger.png)

## 🧠 Note

Tasks are stored **in memory**, so any changes are lost when the server restarts. A database will solve this.