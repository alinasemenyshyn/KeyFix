"""
Модуль конвертації тексту між розкладками клавіатури.

Використовує JSON для перетворення символів.
"""

import json


class Converter:
    def __init__(self, map_language_path):
        # Завантаження символів розкладок клавіатури
        with open(map_language_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        self.maps = data

    def convert(self, text, direction):
        if not text:
            return text

        # Отримання символів для заданого напрямку
        char_map = self.maps.get(direction, {})
        result = []

        # Ітерація по кожному символі та перетворенння знайдених
        for ch in text:
            result.append(char_map.get(ch, ch))  # Якщо символ не знайдено, залишаємо як є

        return "".join(result)
