from fastapi import APIRouter

router = APIRouter()

from .projects import router as projects_router
from .tasks import router as tasks_router

router.include_router(projects_router, prefix="/projects", tags=["projects"])
router.include_router(tasks_router, prefix="/tasks", tags=["tasks"])