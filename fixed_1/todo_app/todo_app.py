import os
from datetime import datetime
from typing import List, Optional
from pathlib import Path

from src.classes.todo_app.models.task import Task
from src.classes.todo_app.models.category import Category
from src.classes.todo_app.models.status import Status
from src.classes.todo_app.repositories.task_repository import TaskRepository
from src.classes.todo_app.repositories.category_repository import CategoryRepository
from src.classes.todo_app.repositories.status_repository import StatusRepository


class TodoApp:
    def __init__(self, data_dir: str):
        self.task_repo = TaskRepository(file_path=data_dir+"/tasks.json")
        self.category_repo = CategoryRepository(file_path=data_dir+"/categories.json")
        self.status_repo = StatusRepository(file_path=data_dir+"/statuses.json")
    
    def add_task(self, title: str, category_id: int, status_id: int, **kwargs) -> Task:
        if not sum([note.category_id == category_id for note in self.task_repo.get_all()]):
            return ValueError
        if not self.status_repo.is_valid_status(status_id):
            return ValueError

        new_id = len(self.task_repo.get_all()) + 1
        task_args = {"id": new_id, "title": title, "category_id": category_id, "status_id": status_id, **kwargs}
        task= Task(**task_args)
        self.task_repo.add(task)
        self.task_repo._save()
        return task
    
    def mark_task_done(self, task_id: int) -> bool:
        if self.task_repo[task_id]:
            self.task_repo[task_id]["status_id"] = "3"
            self._save()
            return True
        else: 
            return False
    
    def get_overdue_tasks(self) -> List[Task]:
        now = datetime.now()
        return [
        task for task in self.task_repo.get_all()
        if task.deadline is not None and task.deadline < now and not task.is_done
        ]


def load_sample_data(app: TodoApp) -> None:
    app.category_repo.add(Category(id=1, name="Работа"))
    app.category_repo.add(Category(id=2, name="Личное"))
    app.category_repo.add(Category(id=3, name="Учеба"))

    # Статусы
    app.status_repo.add(Status(id=1, name="Новая"))
    app.status_repo.add(Status(id=2, name="В работе"))
    app.status_repo.add(Status(id=3, name="Завершена"))

    # Задачи
    app.task_repo.add(Task(
        id=1,
        title="Изучить Python",
        description="Изучить основы языка Python",
        category_id=3,      # совпадает с id категории "Учеба"
        status_id=1,
        deadline=datetime(2024, 2, 1, 23, 59, 59),  # в прошлом -> просрочена
    ))

    app.task_repo.add(Task(
        id=2,
        title="Сделать покупки",
        description="Купить продукты на неделю",
        category_id=2,
        status_id=2,
        repeat_every="week",
    ))

    app.task_repo.add(Task(
        id=3,
        title="Подготовить отчёт",
        description="Подготовить квартальный отчёт",
        category_id=1,
        status_id=1,
        deadline=datetime(2024, 1, 31, 18, 0, 0),   # тоже просрочена
    ))
    app.category_repo._save()
    app.status_repo._save()
    app.task_repo._save()

def print_task(task: Task) -> None:
    for i in task.model_fields.keys():
        print(f"{i}: {getattr(task, i)}") 


def print_tasks(tasks: List[Task]) -> None:
    for i in tasks:
        print_task(i)
    pass


if __name__ == "__main__":
    # Пример использования
    app = TodoApp("src/classes/todo_app/data")
    
    # Загружаем примерные данные
    load_sample_data(app)
    
    for i, k in app.category_repo.dictbyname.items():
        print(f"{i}: {k}")
    print("________________________________________________________________________________")

    
    print("=== Все задачи ===")
    # Теперь работаем с репозиторием напрямую
    all_tasks = app.task_repo.get_all()
    print_tasks(all_tasks)
    print("\n=== Задачи по категории 'Учеба' ===")
    study_tasks = app.task_repo.get_by_category(3)
    print_tasks(study_tasks)
    
    print("\n=== Просроченные задачи ===")
    overdue_tasks = app.get_overdue_tasks()
    print_tasks(overdue_tasks)
    
    # Добавляем новую задачу через высокоуровневый API
    print("\n=== Добавляем новую задачу ===")
    new_task = app.add_task(
        title="Новая задача",
        category_id=1,
        status_id=1,
        description="Это новая задача для демонстрации"
    )
    print_task(new_task) 