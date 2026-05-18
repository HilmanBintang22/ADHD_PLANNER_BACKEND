from fastapi import FastAPI
from app.routes import (
    auth_routes,
    task_routes,
    voice_routes,
    image_routes
)

app = FastAPI(
    title="Smart ADHD Daily Planner API"
)

app.include_router(auth_routes.router)
app.include_router(task_routes.router)
app.include_router(voice_routes.router)
app.include_router(image_routes.router)