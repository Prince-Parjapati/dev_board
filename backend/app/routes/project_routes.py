from fastapi import APIRouter
from app.models import Project

router = APIRouter()

@router.post("/")
async def create_project(name: str, description: str, owner_id: int):
    project = await Project.create(name=name, description=description, owner_id=owner_id)
    return {"message": "Project created", "id": project.id}

@router.get("/")
async def list_projects():
    return await Project.all().prefetch_related("owner")
