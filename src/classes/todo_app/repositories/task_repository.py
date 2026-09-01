from typing import List
from src.classes.todo_app.models.task import Task
from src.classes.todo_app.repositories.base_repository import BaseRepository

class TaskRepository(BaseRepository[Task]):
    def __init__(self, file_path: str):
        super().__init__(file_path, Task)
        self._file_path = file_path
        self._load()

    def get_by_category(self, category_id: int) -> List[Task]:
        ans = []
        for note in self._data.values():
            if note.category_id == category_id:
                ans.append(note)
        return ans

    def get_by_status(self, status_id: int) -> List[Task]:
        ans = []
        for note in self._data.values():
            if note.status_id == status_id:
                ans.append(note)
        return ans