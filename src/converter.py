"""
Модуль конвертації тексту між розкладками клавіатури.

Використовує JSON-мапу для перетворення символів
з однієї розкладки в іншу (наприклад, EN ↔ UK).
"""

import json


class Converter:
    """
    Конвертер тексту між клавіатурними розкладками.

    Працює на основі словника відповідностей символів,
    завантаженого з JSON файлу.
    """

    def __init__(self, map_language_path):
        """
        Ініціалізація конвертера з мапою розкладок.

        Args:
            map_language_path (str): Шлях до JSON файлу з мапою символів
        """
        # Завантаження мапи розкладок клавіатури
        with open(map_language_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        self.maps = data

    def convert(self, text, direction):
        """
        Конвертує текст з однієї розкладки в іншу.

        Args:
            text (str): Вихідний текст для конверсії
            direction (str): Напрямок конверсії (наприклад, "ENG_TO_UKR")

        Returns:
            str: Сконвертований текст
        """
        if not text:
            return text

        # Отримання мапи для заданого напрямку
        char_map = self.maps.get(direction, {})
        result = []

        # Посимвольна конверсія
        for ch in text:
            result.append(char_map.get(ch, ch))  # Якщо символ не знайдено, залишаємо як є

        return "".join(result)
