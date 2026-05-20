import requests
import json
import os
from datetime import datetime
from typing import Optional, Dict, Any

# Конфигурация
API_KEY = "3257be0684e71062e64527f5e568aaf5"  # Ваш рабочий ключ
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
HISTORY_FILE = "weather_history.json"


def load_history() -> list:
    """Загружает историю запросов из файла."""
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_history(history: list) -> None:
    """Сохраняет историю запросов в файл."""
    try:
        with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"⚠️ Не удалось сохранить историю: {e}")


def add_to_history(city: str, weather_data: Dict[str, Any]) -> None:
    """Добавляет запрос в историю."""
    history = load_history()

    if len(history) >= 20:
        history = history[-19:]

    history.append({
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "city": city,
        "temperature": weather_data["main"]["temp"],
        "feels_like": weather_data["main"]["feels_like"],
        "description": weather_data["weather"][0]["description"],
        "humidity": weather_data["main"]["humidity"],
        "wind_speed": weather_data["wind"]["speed"]
    })

    save_history(history)


def get_weather(city: str) -> Optional[Dict[str, Any]]:
    """
    Получает данные о погоде для указанного города.

    Args:
        city (str): Название города

    Returns:
        dict или None: Данные о погоде
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru"
    }

    try:
        print(f"🔍 Поиск погоды для города: {city}...")
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code == 200:
            weather_data = response.json()
            print("✅ Данные получены")
            return weather_data
        elif response.status_code == 404:
            print(f"❌ Город '{city}' не найден")
            return None
        elif response.status_code == 401:
            print("❌ Неверный API ключ")
            return None
        else:
            print(f"❌ Ошибка API: {response.status_code}")
            return None

    except requests.exceptions.ConnectionError:
        print("❌ Ошибка: Нет подключения к интернету")
        return None
    except requests.exceptions.Timeout:
        print("❌ Ошибка: Превышено время ожидания")
        return None
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return None


def display_weather(weather_data: Dict[str, Any], city: str) -> None:
    """Отображает данные о погоде."""
    temp = weather_data["main"]["temp"]
    feels_like = weather_data["main"]["feels_like"]
    humidity = weather_data["main"]["humidity"]
    pressure = weather_data["main"]["pressure"]
    wind_speed = weather_data["wind"]["speed"]
    description = weather_data["weather"][0]["description"]
    clouds = weather_data["clouds"]["all"]

    # Emoji для погоды
    weather_emoji = {
        "ясно": "☀️",
        "небольшая облачность": "🌤️",
        "облачно": "☁️",
        "пасмурно": "☁️",
        "дождь": "🌧️",
        "небольшой дождь": "🌦️",
        "снег": "🌨️",
        "гроза": "⛈️",
        "туман": "🌫️"
    }

    emoji = next((v for k, v in weather_emoji.items() if k in description.lower()), "🌡️")

    print(f"\n{'=' * 60}")
    print(f"    ПОГОДА В ГОРОДЕ {city.upper()} {emoji}")
    print(f"{'=' * 60}")
    print(f"🌡️  Температура:     {temp:.1f}°C (ощущается {feels_like:.1f}°C)")
    print(f"💧 Влажность:        {humidity}%")
    print(f"🔵 Давление:         {pressure} гПа")
    print(f"💨 Ветер:            {wind_speed} м/с")
    print(f"☁️  Облачность:       {clouds}%")
    print(f"📝 Описание:         {description.capitalize()}")
    print(f"{'=' * 60}")

    # Рекомендации
    print("💡 Рекомендации:")
    if temp < 0:
        print("   🧊 Холодно! Оденьтесь теплее.")
    elif temp < 10:
        print("   🧥 Прохладно, возьмите куртку.")
    elif temp < 20:
        print("   👕 Комфортная температура.")
    else:
        print("   ☀️ Тепло! Легкая одежда.")

    if humidity > 80:
        print("   ☂️ Высокая влажность, возможен дождь.")
    if wind_speed > 10:
        print("   💨 Сильный ветер! Будьте осторожны.")


def show_history() -> None:
    """Показывает историю запросов."""
    history = load_history()

    if not history:
        print("📭 История пуста")
        return

    print(f"\n{'=' * 60}")
    print("    ИСТОРИЯ ЗАПРОСОВ")
    print(f"{'=' * 60}")

    for i, entry in enumerate(history, 1):
        print(f"{i:2d}. [{entry['timestamp']}] {entry['city']}: "
              f"{entry['temperature']:.1f}°C, {entry['description']}")

    print(f"{'=' * 60}")


def main():
    """Главное меню приложения."""
    print("=" * 60)
    print("    ПОГОДНОЕ ПРИЛОЖЕНИЕ 🌤️")
    print("=" * 60)

    while True:
        print("\nМЕНЮ:")
        print("1. Узнать погоду")
        print("2. История запросов")
        print("3. Очистить историю")
        print("q. Выход")

        choice = input("\nВыберите действие: ").strip().lower()

        if choice == 'q':
            print("\n👋 До свидания!")
            break

        elif choice == '1':
            city = input("Введите город: ").strip()

            if not city:
                print("❌ Введите название города")
                continue

            weather_data = get_weather(city)

            if weather_data:
                display_weather(weather_data, city)
                add_to_history(city, weather_data)

        elif choice == '2':
            show_history()

        elif choice == '3':
            if os.path.exists(HISTORY_FILE):
                os.remove(HISTORY_FILE)
                print("✅ История очищена")
            else:
                print("📭 История уже пуста")

        else:
            print("❌ Неверный выбор")

        if choice in ['1', '2', '3']:
            input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Программа прервана. До свидания!")