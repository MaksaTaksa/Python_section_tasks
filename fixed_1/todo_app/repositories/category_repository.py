from src.classes.todo_app.models.category import Category
from src.classes.todo_app.repositories.base_repository import BaseRepository
from typing import Optional

class CategoryRepository(BaseRepository[Category]):
    def __init__(self, file_path: str):
        super().__init__(file_path, Category)
        self._file_path = file_path
        self._load()

    def get_by_name(self, name: str) -> Optional[Category]:
        result = 0
        for category in self._data.values():
            if category.name == name.capitalize():
                result = category
        if result != 0:
            return result
        else:
            return None