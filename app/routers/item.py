from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.schemas.item import TaskCreate, TaskRead, TaskUpdate
from app.repositories import item as item_repo

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("/", response_model=list[TaskRead])
async def get_tasks(db: AsyncSession = Depends(get_db)):
    tasks = await item_repo.get_tasks(db)
    return tasks

@router.get("/{task_id}", response_model=TaskRead)   
async def get_task(task_id: int, db: AsyncSession = Depends(get_db)):
    task = await item_repo.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task

@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(data:TaskCreate, db: AsyncSession = Depends(get_db)):
    task = await item_repo.create_task(db, data)
    return task

@router.patch("/{task_id}", response_model=TaskRead)
async def update_task(task_id: int, data: TaskUpdate, db: AsyncSession = Depends(get_db)):
    task = await item_repo.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    task = await item_repo.update_task(db, task, data)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int, db: AsyncSession = Depends(get_db)):
    task = await item_repo.get_task(db, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    await item_repo.delete_task(db, task)
    
