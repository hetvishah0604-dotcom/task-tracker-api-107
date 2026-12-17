from fastapi import APIRouter, Response
from models.taskModel import Task

from controller.taskController import (
    create_task_controller,
    get_tasks_controller,
    get_task_controller,
    update_task_controller,
    delete_task_controller
)

taskRouter = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)



@taskRouter.post("/")
def create_task(task: Task, response: Response):
    return create_task_controller(task, response)



@taskRouter.get("/")
def get_tasks():
    return get_tasks_controller()


@taskRouter.get("/{task_id}")
def get_task(task_id: int, response: Response):
    return get_task_controller(task_id, response)


@taskRouter.put("/{task_id}")
def update_task(task_id: int, task: Task, response: Response):
    return update_task_controller(task_id, task, response)

@taskRouter.delete("/{task_id}")
def delete_task(task_id: int, response: Response):
    return delete_task_controller(task_id, response)