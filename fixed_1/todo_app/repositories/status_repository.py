from src.classes.todo_app.models.status import Status
from src.classes.todo_app.repositories.base_repository import BaseRepository

class StatusRepository(BaseRepository[Status]):
    def __init__(self, file_path: str):
        super().__init__(file_path, Status)
        self._file_path = file_path
        self._load()
        if not self._data:
            self._init_default_statuses()


    def _init_default_statuses(self) -> None:
        self._data = {1: Status(id=1, name="В ожидании"), 2 : Status(id=2, name="В работе"), 3: Status(id=3, name="Завершено")}

    def is_valid_status(self, status_id: int) -> bool:
        status_ids = set([int(status.id) for status in self._data.values()])
        return status_id in status_ids