import json
from datetime import datetime
from json import JSONEncoder
from typing import TypeVar, Generic, Dict, Optional, Type, List
from pydantic import BaseModel
import os

T = TypeVar('T', bound=BaseModel)

class DateTimeEncoder(JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)

class BaseRepository(Generic[T]):
    def __init__(self, file_path: str, model: Type[T]):
        self._file_path = file_path
        self._model = model
        self._data: Dict[int, T] = {}
        self._load()

    def _load(self) -> None:
        if os.path.exists(self._file_path):
            with open(self._file_path, "r") as opened_file:
               self._data = json.load(opened_file)
               opened_file.close()
            self._data = {int(k) : self._model(**v) for k, v in self._data.items()}
    def _save(self) -> None:
        items = dict(self._data)
        for i in items:
            items[i] = items[i].model_dump()
        with open(self._file_path, "w") as opened_file:
            json.dump(items, opened_file, indent = 4, default=str)
            opened_file.close()

    def add(self, item: T) -> T:
        idx = item.id
        if idx not in list(self._data.keys()):
            self._data[idx] = item
            self._save()
            return item
        else:
            raise ValueError(f"Item with id {idx} already exists")
        
    def get(self, id_: int) -> Optional[T]:
        try:
            return self._data[id_] 
        except:
            return None
    
    def get_all(self) -> List[T]:
        return list(self._data.values())
        
    def update(self, id_: int, **kwargs) -> bool:
        try:
            for field in kwargs:
                setattr(self.get(id_), field, kwargs[field])
            self._save()
            return True
        except:
            return False

    def delete(self, id_: int) -> bool:
        if id_ in list(self._data.keys()):
            del self._data[id_]
            self._save()
            return True
        else:
            return False