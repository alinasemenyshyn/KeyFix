"""
Модуль управління налаштуваннями додатку.

Відповідає за:
- Завантаження налаштувань з JSON
- Збереження налаштувань
- Надання значень за замовчуванням
"""

import json
from pathlib import Path


class Settings:
    """
    Клас для роботи з налаштуваннями додатку.

    Зберігає налаштування у файл data/settings.json.
    """

    def __init__(self):
        """Ініціалізація з шляхом до файлу та значеннями за замовчуванням."""

        # Шлях до JSON файлу з налаштуваннями
        self.file_path = Path(__file__).parent.parent / "data" / "settings.json"

        # Налаштування за замовчуванням
        self.defaults = {
            "theme": "Dark",  # Тема інтерфейсу (Dark/Light)
            "app_mode": "Open",  # Режим роботи (Open/Close)
            "target_language": "Ukrainian",  # Цільова мова
            "source_language": "English",  # Вихідна мова
            "hotkeys": "<ctrl>+<alt>+c",  # Комбінація гарячих клавіш
            "direction": "ENG_TO_UKR"  # Напрямок конверсії
        }

    def load_settings(self):
        """
        Завантажує налаштування з файлу JSON.

        Returns:
            dict: Словник з налаштуваннями (defaults + збережені)
        """
        # Якщо файл не існує, повертаємо значення за замовчуванням
        if not self.file_path.exists():
            return self.defaults

        try:
            # Читання та об'єднання з defaults
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {**self.defaults, **data}
        except Exception as e:
            print(f"Помилка читання налаштувань: {e}")
            return self.defaults

    def save_settings(self, data):
        """
        Зберігає налаштування у файл JSON.

        Args:
            data (dict): Словник з налаштуваннями для збереження
        """
        try:
            # Створення директорії, якщо не існує
            self.file_path.parent.mkdir(parents=True, exist_ok=True)

            # Запис у файл з форматуванням
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            print("Налаштування збережено успішно.")
        except Exception as e:
            print(f"Не вдалося зберегти налаштування: {e}")
