from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise
from app.config import settings, TORTOISE_DB_URL
from app.routes import user_routes, project_routes, task_routes

app = FastAPI(title="Collaboration Platform API")

# Routes
app.include_router(user_routes.router, prefix="/users", tags=["Users"])
app.include_router(project_routes.router, prefix="/projects", tags=["Projects"])
app.include_router(task_routes.router, prefix="/tasks", tags=["Tasks"])

# Tortoise ORM setup
register_tortoise(
    app,
    db_url=TORTOISE_DB_URL,
    modules={"models": ["app.models"]},
    generate_schemas=True,  # Automatically create tables
    add_exception_handlers=True,
)

@app.get("/")
async def root():
    return {"message": "Collaboration Platform API is running 🚀"}
