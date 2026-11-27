from fastapi import APIRouter, HTTPException, status

from app.models.task import Task, TaskCreate, TaskUpdate, TaskPatch
from app.services.task_service import task_service


router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.post(
    "",
    response_model=Task,
    status_code=status.HTTP_201_CREATED
)
def create_task(task: TaskCreate):
    return task_service.create_task(task)


@router.get("", response_model=list[Task])
def get_tasks():
    return task_service.get_tasks()


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int):
    task = task_service.get_task(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskUpdate):
    task = task_service.update_task(task_id, updated_task)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.patch("/{task_id}", response_model=Task)
def patch_task(task_id: int, patch: TaskPatch):
    task = task_service.get_task(task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    updates = patch.model_dump(exclude_unset=True)

    if any(value is None for value in updates.values()):
        raise HTTPException(
            status_code=422,
            detail="Task fields cannot be null"
        )

    return task_service.patch_task(task_id, patch)


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_task(task_id: int):
    deleted = task_service.delete_task(task_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )