from asyncio import Task

from fastapi import Response
from models.taskModel import Task

tasks = []
task_id = 0


def create_task_controller(task: Task, response: Response):
    global task_id
    task_id += 1
    task.id = task_id
    tasks.append(task)
    response.status_code = 201
    return {
        "isSuccess": True,
        "message": "Task created successfully",
        "task": task
    }


def get_tasks_controller():
    return {
        "isSuccess": True,
        "tasks": tasks
    }


def get_task_controller(task_id: int, response: Response):
    for task in tasks:
        if task.id == task_id:
            return {"isSuccess": True, "task": task}

    response.status_code = 404
    return {"isSuccess": False, "message": "Task not found"}


def update_task_controller(task_id: int, task: Task, response: Response):
    for i, existing_task in enumerate(tasks):
        if existing_task.id == task_id:
            task.id = task_id
            tasks[i] = task
            return {
                "isSuccess": True,
                "message": "Task updated successfully",
                "task": task
            }

    response.status_code = 404
    return {"isSuccess": False, "message": "Task not found"}


def delete_task_controller(task_id: int, response: Response):
    for i, task in enumerate(tasks):
        if task.id == task_id:
            deleted_task = tasks.pop(i)
            return {
                "isSuccess": True,
                "message": "Task deleted successfully",
                "task": deleted_task
            }

    response.status_code = 404
    return {"isSuccess": False, "message": "Task not found"}
