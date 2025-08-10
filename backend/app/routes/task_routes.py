from fastapi import APIRouter
from app.models import Task

router = APIRouter()

@router.post("/")
async def create_task(title: str, description: str, project_id: int):
    task = await Task.create(title=title, description=description, project_id=project_id)
    return {"message": "Task created", "id": task.id}

@router.get("/")
async def list_tasks():
    return await Task.all().prefetch_related("project")
