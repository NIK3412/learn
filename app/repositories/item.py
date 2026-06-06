from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.item import Tasks
from app.schemas.item import TaskBase, TaskCreate, TaskRead, TaskUpdate

async def get_tasks(db: AsyncSession) -> list[Tasks]:
    stmt = select(Tasks).order_by(Tasks.id)
    result = await db.execute(stmt)
    return list(result.scalars().all())

async def get_task(db:AsyncSession, task_id:int) -> Tasks|None:
    smth = select(Tasks).where(Tasks.id == task_id)
    result = await db.execute(smth)
    return result.scalars().first()

async def create_task(db:AsyncSession, data:TaskCreate) -> Tasks:
    new_task = Tasks(**data.model_dump())
    db.add(new_task)
    await db.commit()
    await db.refresh(new_task)
    return new_task

async def update_task(db:AsyncSession, task:Tasks, data:TaskUpdate) -> Tasks:
    for k, v in data.model_dump(exclude_unset=True).items():
        setattr(task, k, v)
    await db.commit()
    await db.refresh(task)
    return task
        
async def delete_task (db:AsyncSession, task:Tasks) -> None:
    await db.delete(task)
    await db.commit()
        
        
        
        