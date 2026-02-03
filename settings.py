import json
from pathlib import Path


class Settings:
    def __init__(self):
        self.file_path = Path(__file__).parent.parent / "data" / "settings.json"

        self.defaults = {
            "theme": "Dark"
            , "app_mode": "Open"
            , "target_language": "Ukrainian"
            , "source_language": "English"
            , "hotkeys": "<ctrl>+<alt>+c"
            , "direction": "ENG_TO_UKR"
        }

    def load_settings(self):
        if not self.file_path.exists():
            return self.defaults

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {**self.defaults, **data}
        except Exception as e:
            print(f"Помилка читання налаштувань: {e}")
            return self.defaults

    def save_settings(self, data):
        """Зберігає словник data у файл JSON."""
        try:
            self.file_path.parent.mkdir(parents=True, exist_ok=True)

            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            print("Налаштування збережено успішно.")
        except Exception as e:
            print(f"Не вдалося зберегти налаштування: {e}")