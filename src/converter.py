import json

class Converter:
    def __init__(self, map_language_path):
        with open(map_language_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        self.maps = data

    def convert(self, text, direction):
        """Конвертує текст за словником."""
        if not text:
            return text

        char_map = self.maps.get(direction, {})
        result = []

        for ch in text:
            result.append(char_map.get(ch, ch))

        return "".join(result)