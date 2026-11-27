
from app.models.task import Task, TaskCreate, TaskUpdate, TaskPatch


class TaskService:
    def __init__(self):
        self.tasks: list[Task] = []
        self.next_task_id = 1

    def create_task(self, task_data: TaskCreate) -> Task:
        new_task = Task(
            id=self.next_task_id,
            title=task_data.title,
            description=task_data.description
        )

        self.tasks.append(new_task)
        self.next_task_id += 1

        return new_task

    def get_tasks(self) -> list[Task]:
        return self.tasks

    def get_task(self, task_id: int) -> Task | None:
        for task in self.tasks:
            if task.id == task_id:
                return task

        return None

    def update_task(
        self,
        task_id: int,
        task_data: TaskUpdate
    ) -> Task | None:
        for index, task in enumerate(self.tasks):
            if task.id == task_id:
                replacement = Task(
                    id=task_id,
                    title=task_data.title,
                    description=task_data.description,
                    completed=task_data.completed
                )

                self.tasks[index] = replacement
                return replacement

        return None

    def patch_task(
        self,
        task_id: int,
        task_data: TaskPatch
    ) -> Task | None:
        for index, task in enumerate(self.tasks):
            if task.id == task_id:
                updates = task_data.model_dump(
                    exclude_unset=True
                )

                updated_task = task.model_copy(
                    update=updates
                )

                self.tasks[index] = updated_task
                return updated_task

        return None

    def delete_task(self, task_id: int) -> bool:
        for index, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(index)
                return True

        return False

    def reset(self):
        self.tasks.clear()
        self.next_task_id = 1


task_service = TaskService()
