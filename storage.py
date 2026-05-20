import json
from typing import Dict, List, Optional, Any
from pathlib import Path
from models import Project, Task


class ProjectRepository:
    """Репозиторий для работы с проектами (паттерн Repository)"""

    def __init__(self, storage_file: str = "data/projects.json"):
        self._storage_file = Path(storage_file)
        self._storage_file.parent.mkdir(exist_ok=True)
        self._projects: Dict[int, Project] = {}
        self._next_project_id = 1
        self._load()

    def _load(self):
        """Загрузить данные из файла"""
        try:
            if self._storage_file.exists():
                with open(self._storage_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self._projects = {
                        int(pid): Project.from_dict(project_data)
                        for pid, project_data in data['projects'].items()
                    }
                    self._next_project_id = data['next_project_id']
        except Exception as e:
            print(f"⚠️ Ошибка загрузки данных: {e}")
            self._projects = {}
            self._next_project_id = 1

    def _save(self):
        """Сохранить данные в файл"""
        try:
            data = {
                'projects': {
                    str(pid): project.to_dict()
                    for pid, project in self._projects.items()
                },
                'next_project_id': self._next_project_id
            }
            with open(self._storage_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️ Ошибка сохранения данных: {e}")

    def create_project(self, name: str, description: str = "") -> Project:
        """Создать новый проект"""
        project = Project(id=self._next_project_id, name=name, description=description)
        self._projects[project.id] = project
        self._next_project_id += 1
        self._save()
        return project

    def get_project(self, project_id: int) -> Optional[Project]:
        """Получить проект по ID"""
        return self._projects.get(project_id)

    def get_all_projects(self) -> List[Project]:
        """Получить все проекты"""
        return list(self._projects.values())

    def update_project(self, project: Project):
        """Обновить проект"""
        if project.id in self._projects:
            self._projects[project.id] = project
            self._save()

    def delete_project(self, project_id: int) -> bool:
        """Удалить проект"""
        if project_id in self._projects:
            del self._projects[project_id]
            self._save()
            return True
        return False

    def find_projects_by_name(self, name: str) -> List[Project]:
        """Найти проекты по имени"""
        return [
            project for project in self._projects.values()
            if name.lower() in project.name.lower()
        ]

    def get_projects_stats(self) -> Dict[str, Any]:
        """Получить общую статистику"""
        total_projects = len(self._projects)
        total_tasks = sum(len(project.get_tasks()) for project in self._projects.values())
        overdue_tasks = sum(len(project.get_overdue_tasks()) for project in self._projects.values())

        return {
            'total_projects': total_projects,
            'total_tasks': total_tasks,
            'overdue_tasks': overdue_tasks
        }