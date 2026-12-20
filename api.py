
import hmac
import logging

from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field

from config import API_KEY, LOG_FILE
from task_manager import add_task, complete_task, load_tasks, add_update, load_updates, delete_task

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    force=True,
)

app = FastAPI(title="Internal Automation API")
key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def check_key(key: str = Depends(key_header)):
    if not key or not hmac.compare_digest(key, API_KEY):
        logging.warning("Invalid API key")
        raise HTTPException(status_code=401, detail="Invalid API key")


class TaskIn(BaseModel):
    title: str = Field(min_length=1, pattern=r"\S")

class UpdateIn(BaseModel):
    member: str = Field(min_length=1)
    message: str = Field(min_length=1)

@app.exception_handler(Exception)
async def handle_errors(request: Request, exc: Exception):
    logging.error("Error on %s: %s", request.url.path, exc)
    return JSONResponse(status_code=500, content={"detail": "Server error"})


@app.get("/tasks", dependencies=[Depends(check_key)])
def list_tasks():
    return load_tasks()


@app.post("/tasks", status_code=201, dependencies=[Depends(check_key)])
def create_task(data: TaskIn):
    logging.info("Task added: %s", data.title)
    return add_task(data.title)


@app.put("/tasks/{task_id}/complete", dependencies=[Depends(check_key)])
def finish_task(task_id: int):
    if not complete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    logging.info("Task completed: %s", task_id)
    return {"message": "Task completed"}

@app.get("/updates", dependencies=[Depends(check_key)])
def list_updates():
    return load_updates()


@app.post("/updates", status_code=201, dependencies=[Depends(check_key)])
def create_update(data: UpdateIn):
    logging.info("Update added by: %s", data.member)
    return add_update(data.member, data.message)

@app.delete("/tasks/{task_id}", dependencies=[Depends(check_key)])
def remove_task(task_id: int):
    if not delete_task(task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    logging.info("Task deleted: %s", task_id)
    return {"message": "Task deleted"}