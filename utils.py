from datetime import datetime, date
from typing import Optional
from models import Priority, Status


class InputHelper:
    """Хелпер для ввода данных"""

    @staticmethod
    def get_string(prompt: str, default: str = "") -> str:
        """Получить строку от пользователя"""
        if default:
            prompt = f"{prompt} [{default}]: "
        else:
            prompt = f"{prompt}: "

        while True:
            value = input(prompt).strip()
            if value:
                return value
            elif default:
                return default
            else:
                print("⚠️ Поле не может быть пустым")

    @staticmethod
    def get_int(prompt: str, min_val: Optional[int] = None,
                max_val: Optional[int] = None) -> int:
        """Получить целое число от пользователя"""
        while True:
            try:
                value = int(input(f"{prompt}: "))
                if min_val is not None and value < min_val:
                    print(f"⚠️ Значение должно быть не меньше {min_val}")
                elif max_val is not None and value > max_val:
                    print(f"⚠️ Значение должно быть не больше {max_val}")
                else:
                    return value
            except ValueError:
                print("⚠️ Введите целое число")

    @staticmethod
    def get_date(prompt: str) -> Optional[date]:
        """Получить дату от пользователя"""
        while True:
            value = input(f"{prompt} (ГГГГ-ММ-ДД или Enter для пропуска): ").strip()
            if not value:
                return None

            try:
                return date.fromisoformat(value)
            except ValueError:
                print("⚠️ Неверный формат даты. Используйте ГГГГ-ММ-ДД")

    @staticmethod
    def select_priority() -> Priority:
        """Выбрать приоритет"""
        print("\nВыберите приоритет:")
        for i, priority in enumerate(Priority, 1):
            print(f"  {i}. {priority.value}")

        while True:
            try:
                choice = InputHelper.get_int("Ваш выбор", 1, len(Priority))
                return list(Priority)[choice - 1]
            except (ValueError, IndexError):
                print("⚠️ Неверный выбор")

    @staticmethod
    def select_status() -> Status:
        """Выбрать статус"""
        print("\nВыберите статус:")
        for i, status in enumerate(Status, 1):
            print(f"  {i}. {status.value}")

        while True:
            try:
                choice = InputHelper.get_int("Ваш выбор", 1, len(Status))
                return list(Status)[choice - 1]
            except (ValueError, IndexError):
                print("⚠️ Неверный выбор")


class DisplayHelper:
    """Хелпер для отображения данных"""

    @staticmethod
    def print_header(text: str):
        """Вывести заголовок"""
        print("\n" + "=" * 50)
        print(f"  {text}")
        print("=" * 50)

    @staticmethod
    def print_success(message: str):
        """Вывести сообщение об успехе"""
        print(f"✅ {message}")

    @staticmethod
    def print_error(message: str):
        """Вывести сообщение об ошибке"""
        print(f"❌ {message}")

    @staticmethod
    def print_warning(message: str):
        """Вывести предупреждение"""
        print(f"⚠️ {message}")

    @staticmethod
    def print_task_details(task):
        """Вывести детальную информацию о задаче"""
        print("\n" + "-" * 40)
        print(f"📋 Задача #{task.id}: {task.name}")
        print("-" * 40)
        print(f"📝 Описание: {task.description}")
        print(f"👤 Исполнитель: {task.assignee or 'Не назначен'}")
        print(f"📅 Срок: {task.due_date or 'Не установлен'}")
        print(f"🎯 Приоритет: {task.priority.value}")
        print(f"📊 Статус: {task.status.value}")
        print(f"📌 Создана: {task.created_at.strftime('%Y-%m-%d %H:%M')}")

        if task.is_overdue:
            print("⚠️ ⚠️ ⚠️ ЗАДАЧА ПРОСРОЧЕНА!")

        if task.get_comments():
            print("\n💬 Комментарии:")
            for comment in task.get_comments():
                print(f"   • {comment}")

    @staticmethod
    def print_project_details(project):
        """Вывести детальную информацию о проекте"""
        print("\n" + "=" * 60)
        print(f"📁 Проект #{project.id}: {project.name}")
        print("=" * 60)
        print(f"📝 Описание: {project.description}")
        print(f"📅 Создан: {project.created_at.strftime('%Y-%m-%d %H:%M')}")
        print(f"🔄 Обновлен: {project.updated_at.strftime('%Y-%m-%d %H:%M')}")

        stats = project.get_stats()
        print(f"\n📊 Статистика проекта:")
        print(f"   Всего задач: {stats['total']}")
        print(f"   Прогресс: {stats['progress']}%")
        print(f"   Просрочено: {stats['overdue']}")

        if stats['by_status']:
            print(f"   По статусам:")
            for status, count in stats['by_status'].items():
                print(f"     • {status}: {count}")