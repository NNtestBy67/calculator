import json
import os
from datetime import datetime

FILE_NAME = "books.json"


def load_books():
    """Загрузка данных из JSON-файла."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_books(books):
    """Сохранение данных в JSON-файл."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=4)


def add_book():
    """Добавление новой книги."""
    books = load_books()

    author = input("Введите автора: ").strip()
    title = input("Введите название книги: ").strip()

    # Проверка на дубликаты
    for book in books:
        if book["автор"] == author and book["название"] == title:
            print("Ошибка: такая книга уже существует!")
            return

    # Валидация оценки
    while True:
        try:
            rating = int(input("Введите оценку (1-5): ").strip())
            if 1 <= rating <= 5:
                break
            else:
                print("Оценка должна быть от 1 до 5!")
        except ValueError:
            print("Введите целое число!")

    # Валидация даты
    while True:
        date_str = input("Введите дату прочтения (ГГГГ-ММ-ДД): ").strip()
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            break
        except ValueError:
            print("Неверный формат даты! Используйте ГГГГ-ММ-ДД")

    book = {
        "автор": author,
        "название": title,
        "оценка": rating,
        "дата_прочтения": date_str
    }

    books.append(book)
    save_books(books)
    print(f"Книга '{title}' успешно добавлена!")


def show_all_books():
    """Вывод списка всех книг."""
    books = load_books()

    if not books:
        print("Список книг пуст.")
        return

    print("\nСписок прочитанных книг:")
    print("-" * 60)
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['автор']} - '{book['название']}' "
              f"[Оценка: {book['оценка']}/5, Дата: {book['дата_прочтения']}]")
    print("-" * 60)


def show_average_rating():
    """Вывод средней оценки."""
    books = load_books()

    if not books:
        print("Список книг пуст.")
        return

    average = sum(book["оценка"] for book in books) / len(books)
    print(f"\nСредняя оценка: {average:.2f}/5 (всего книг: {len(books)})")


def show_author_stats():
    """Статистика по авторам."""
    books = load_books()

    if not books:
        print("Список книг пуст.")
        return

    author_count = {}
    for book in books:
        author = book["автор"]
        author_count[author] = author_count.get(author, 0) + 1

    print("\nСтатистика по авторам:")
    print("-" * 40)
    for author, count in sorted(author_count.items(), key=lambda x: x[1], reverse=True):
        print(f"{author}: {count} книг(а/и)")
    print("-" * 40)


def delete_book():
    """Удаление книги."""
    books = load_books()

    if not books:
        print("Список книг пуст. Нечего удалять.")
        return

    show_all_books()

    try:
        index = int(input("\nВведите номер книги для удаления: ").strip()) - 1
        if 0 <= index < len(books):
            deleted_book = books.pop(index)
            save_books(books)
            print(f"Книга '{deleted_book['название']}' удалена!")
        else:
            print("Неверный номер книги!")
    except ValueError:
        print("Введите корректный номер!")


def main():
    """Главный цикл приложения."""
    while True:
        print("\n" + "=" * 30)
        print("ТРЕКЕР ПРОЧИТАННЫХ КНИГ")
        print("=" * 30)
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("5. Удалить книгу")
        print("6. Выход")
        print("=" * 30)

        choice = input("Выберите действие (1-6): ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            show_all_books()
        elif choice == "3":
            show_average_rating()
        elif choice == "4":
            show_author_stats()
        elif choice == "5":
            delete_book()
        elif choice == "6":
            print("До свидания!")
            break
        else:
            print("Неверный выбор! Попробуйте снова.")


if __name__ == "__main__":
    main()