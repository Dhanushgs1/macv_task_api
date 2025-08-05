from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app import schemas, crud
from app.dependencies import get_db

router = APIRouter()

@router.post("/", response_model=schemas.TaskResponse)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db=db, task=task)

@router.get("/", response_model=List[schemas.TaskResponse])
def read_tasks(
    status: Optional[str] = None,
    priority: Optional[int] = None,
    due_date: Optional[date] = None,
    project_id: Optional[int] = None,
    sort_by: Optional[str] = Query(None, regex="^(priority|due_date)$"),
    limit: int = 10,
    skip: int = 0,
    db: Session = Depends(get_db)
):
    return crud.get_tasks(
        db,
        status=status,
        priority=priority,
        due_date=due_date,
        project_id=project_id,
        sort_by=sort_by,
        limit=limit,
        skip=skip
    )

@router.get("/{task_id}", response_model=schemas.TaskResponse)
def read_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db=db, task_id=task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.patch("/{task_id}", response_model=schemas.TaskResponse)
def update_task(task_id: int, task: schemas.TaskUpdate, db: Session = Depends(get_db)):
    updated_task = crud.update_task(db=db, task_id=task_id, task=task)
    if updated_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_task

@router.delete("/{task_id}", response_model=schemas.TaskResponse)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    deleted_task = crud.delete_task(db=db, task_id=task_id)
    if deleted_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return deleted_task