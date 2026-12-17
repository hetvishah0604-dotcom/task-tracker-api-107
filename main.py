from fastapi import FastAPI
from routers.taskRouter import taskRouter

app = FastAPI()

app.include_router(taskRouter)

@app.get("/")
def home():
    return {
        "isSuccess": True,
        "message": "Welcome to task Tracker API!!!!!!"
    }