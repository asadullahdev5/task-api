from fastapi import FastAPI 
from fastapi.responses import JSONResponse
from fastapi import FastAPI, Response

app = FastAPI()

tasks = [
    {'id': 1, 'title': "Learn FastAPI", "done": False},
    {'id': 2, 'title': "Build Task API", "done": False},
    {'id': 3, 'title': "Push to GitHub", "done": True},
]


@app.get("/")
def root():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"]
    }

@app.get("/health")
def health():
    return{"status": "ok"}


@app.get("/tasks")
def get_tasks():
    return tasks


@app.get('/tasks/{id}')
def get_task(id: int):
    for task in tasks:
        if task['id'] == id:
            return task

    return JSONResponse(
        status_code = 404,
        content = {'error': f"Task {id} not found"}
    )


@app.post("/tasks")
def create_task(payload: dict):
    title = payload.get("title")

    if not title or not str(title).strip():
        return JSONResponse(
            status_code = 400,
            content={"error": "Title is required"}
        )

    new_id = max([task["id"] for task in tasks], default=0) + 1

    new_task = {
        "id": new_id,
        "title": title,
        "done": False
    }

    tasks.append(new_task)

    return JSONResponse(status_code=201, content=new_task)


@app.put("/tasks/{task_id}")
def update_task(task_id: int, payload: dict):
    for task in tasks:
        if task["id"] == task_id:
            title = payload.get("title")
            done = payload.get("done")

            if title is None and done is None:
                return JSONResponse(
                    status_code=400,
                    content={"error": "Nothing to update"}
                )

            if title is not None and not str(title).strip():
                return JSONResponse(
                    status_code=400,
                    content={"error": "Title is required"}
                )

            if done is not None and not isinstance(done, bool):
                return JSONResponse(
                    status_code=400,
                    content={"error": "Done must be true or false"}
                )

            if title is not None:
                task["title"] = title

            if done is not None:
                task["done"] = done

            return task

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=204)

    return JSONResponse(
        status_code=404,
        content={"error": f"Task {task_id} not found"}
    )