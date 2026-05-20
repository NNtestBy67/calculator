from abc import ABC, abstractmethod
from datetime import datetime, date
from enum import Enum
from typing import List, Optional, Dict, Any
import json


class Status(Enum):
    """Статусы задач"""
    TODO = "К выполнению"
    IN_PROGRESS = "В процессе"
    REVIEW = "На проверке"
    DONE = "Выполнено"
    BLOCKED = "Заблокировано"


class Priority(Enum):
    """Приоритеты задач"""
    LOW = "Низкий"
    MEDIUM = "Средний"
    HIGH = "Высокий"
    CRITICAL = "Критический"


class BaseEntity(ABC):
    """Базовый класс для всех сущностей"""

    def __init__(self, id: int, name: str, description: str = ""):
        self._id = id
        self._name = name
        self._description = description
        self._created_at = datetime.now()
        self._updated_at = datetime.now()

    @property
    def id(self) -> int:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        self._name = value
        self._updated_at = datetime.now()

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: str):
        self._description = value
        self._updated_at = datetime.now()

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Преобразование в словарь для сериализации"""
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, data: Dict[str, Any]):
        """Создание из словаря"""
        pass


class Task(BaseEntity):
    """Класс задачи"""

    def __init__(self, id: int, name: str, description: str = "",
                 assignee: str = "", due_date: Optional[date] = None,
                 priority: Priority = Priority.MEDIUM):
        super().__init__(id, name, description)
        self._assignee = assignee
        self._due_date = due_date
        self._priority = priority
        self._status = Status.TODO
        self._comments: List[str] = []

    @property
    def assignee(self) -> str:
        return self._assignee

    @assignee.setter
    def assignee(self, value: str):
        self._assignee = value
        self._updated_at = datetime.now()

    @property
    def due_date(self) -> Optional[date]:
        return self._due_date

    @due_date.setter
    def due_date(self, value: Optional[date]):
        self._due_date = value
        self._updated_at = datetime.now()

    @property
    def priority(self) -> Priority:
        return self._priority

    @priority.setter
    def priority(self, value: Priority):
        self._priority = value
        self._updated_at = datetime.now()

    @property
    def status(self) -> Status:
        return self._status

    @status.setter
    def status(self, value: Status):
        self._status = value
        self._updated_at = datetime.now()

    @property
    def is_overdue(self) -> bool:
        """Проверка просрочена ли задача"""
        if not self._due_date:
            return False
        return self._due_date < date.today() and self._status != Status.DONE

    def add_comment(self, comment: str):
        """Добавить комментарий к задаче"""
        self._comments.append(f"{datetime.now().strftime('%Y-%m-%d %H:%M')}: {comment}")
        self._updated_at = datetime.now()

    def get_comments(self) -> List[str]:
        """Получить все комментарии"""
        return self._comments.copy()

    def to_dict(self) -> Dict[str, Any]:
        """Сериализация задачи"""
        return {
            'id': self._id,
            'name': self._name,
            'description': self._description,
            'assignee': self._assignee,
            'due_date': self._due_date.isoformat() if self._due_date else None,
            'priority': self._priority.value,
            'status': self._status.value,
            'comments': self._comments,
            'created_at': self._created_at.isoformat(),
            'updated_at': self._updated_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """Десериализация задачи"""
        task = cls(
            id=data['id'],
            name=data['name'],
            description=data['description'],
            assignee=data['assignee'],
            due_date=date.fromisoformat(data['due_date']) if data['due_date'] else None,
            priority=Priority(data['priority'])
        )
        task._status = Status(data['status'])
        task._comments = data['comments']
        task._created_at = datetime.fromisoformat(data['created_at'])
        task._updated_at = datetime.fromisoformat(data['updated_at'])
        return task

    def __str__(self):
        status_icon = {
            Status.TODO: "📝",
            Status.IN_PROGRESS: "⚙️",
            Status.REVIEW: "👀",
            Status.DONE: "✅",
            Status.BLOCKED: "🚫"
        }

        priority_icon = {
            Priority.LOW: "🔵",
            Priority.MEDIUM: "🟡",
            Priority.HIGH: "🟠",
            Priority.CRITICAL: "🔴"
        }

        overdue = " ⚠️ ПРОСРОЧЕНО" if self.is_overdue else ""
        return (f"{status_icon[self._status]} {priority_icon[self._priority]} "
                f"#{self._id}: {self._name} ({self._status.value})"
                f"{overdue}")


class Project(BaseEntity):
    """Класс проекта (использует паттерн Composite)"""

    def __init__(self, id: int, name: str, description: str = ""):
        super().__init__(id, name, description)
        self._tasks: Dict[int, Task] = {}
        self._next_task_id = 1

    def add_task(self, task: Task):
        """Добавить задачу в проект"""
        self._tasks[task.id] = task
        self._updated_at = datetime.now()

    def create_task(self, name: str, **kwargs) -> Task:
        """Создать новую задачу в проекте"""
        task = Task(id=self._next_task_id, name=name, **kwargs)
        self._next_task_id += 1
        self.add_task(task)
        return task

    def remove_task(self, task_id: int) -> bool:
        """Удалить задачу из проекта"""
        if task_id in self._tasks:
            del self._tasks[task_id]
            self._updated_at = datetime.now()
            return True
        return False

    def get_task(self, task_id: int) -> Optional[Task]:
        """Получить задачу по ID"""
        return self._tasks.get(task_id)

    def get_tasks(self) -> List[Task]:
        """Получить все задачи"""
        return list(self._tasks.values())

    def get_tasks_by_status(self, status: Status) -> List[Task]:
        """Получить задачи по статусу"""
        return [task for task in self._tasks.values() if task.status == status]

    def get_tasks_by_assignee(self, assignee: str) -> List[Task]:
        """Получить задачи по исполнителю"""
        return [task for task in self._tasks.values() if task.assignee == assignee]

    def get_overdue_tasks(self) -> List[Task]:
        """Получить просроченные задачи"""
        return [task for task in self._tasks.values() if task.is_overdue]

    def get_stats(self) -> Dict[str, Any]:
        """Получить статистику по проекту"""
        total = len(self._tasks)
        if total == 0:
            return {'total': 0, 'by_status': {}, 'progress': 0}

        by_status = {}
        for status in Status:
            count = len(self.get_tasks_by_status(status))
            if count > 0:
                by_status[status.value] = count

        done_count = len(self.get_tasks_by_status(Status.DONE))
        progress = (done_count / total) * 100 if total > 0 else 0

        return {
            'total': total,
            'by_status': by_status,
            'progress': round(progress, 1),
            'overdue': len(self.get_overdue_tasks())
        }

    def to_dict(self) -> Dict[str, Any]:
        """Сериализация проекта"""
        return {
            'id': self._id,
            'name': self._name,
            'description': self._description,
            'next_task_id': self._next_task_id,
            'tasks': [task.to_dict() for task in self._tasks.values()],
            'created_at': self._created_at.isoformat(),
            'updated_at': self._updated_at.isoformat()
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Project':
        """Десериализация проекта"""
        project = cls(
            id=data['id'],
            name=data['name'],
            description=data['description']
        )
        project._next_task_id = data['next_task_id']
        project._tasks = {
            task_data['id']: Task.from_dict(task_data)
            for task_data in data['tasks']
        }
        project._created_at = datetime.fromisoformat(data['created_at'])
        project._updated_at = datetime.fromisoformat(data['updated_at'])
        return project

    def __str__(self):
        stats = self.get_stats()
        return (f"📁 Проект #{self._id}: {self._name}\n"
                f"   📋 Задачи: {stats['total']} | 📈 Прогресс: {stats['progress']}%\n"
                f"   📝 Описание: {self._description[:50]}...")


# Паттерн Observer для уведомлений
class Observer(ABC):
    """Абстрактный наблюдатель"""

    @abstractmethod
    def update(self, message: str):
        pass


class NotificationObserver(Observer):
    """Наблюдатель для уведомлений"""

    def __init__(self, name: str):
        self._name = name
        self._messages: List[str] = []

    def update(self, message: str):
        self._messages.append(f"[{datetime.now().strftime('%H:%M:%S')}] {message}")
        print(f"🔔 {self._name}: {message}")

    def get_messages(self) -> List[str]:
        return self._messages


class Observable:
    """Наблюдаемый объект"""

    def __init__(self):
        self._observers: List[Observer] = []

    def add_observer(self, observer: Observer):
        self._observers.append(observer)

    def remove_observer(self, observer: Observer):
        self._observers.remove(observer)

    def notify_observers(self, message: str):
        for observer in self._observers:
            observer.update(message)