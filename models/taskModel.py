from pydantic import BaseModel, Field
from typing import Optional, Literal

class Task(BaseModel):
    id: Optional[int] = None
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"] = "pending"
