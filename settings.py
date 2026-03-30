import json
import os
import platform
from pathlib import Path


class Settings:
    def __init__(self):
        system = platform.system()

        if system == "Windows":
            app_data = os.getenv('APPDATA')
            self.settings_dir = Path(app_data) / "KeyFix"

        elif system == "Darwin":
            self.settings_dir = Path.home() / "Library" / "Application Support" / "KeyFix"

        else:
            self.settings_dir = Path.home() / ".config" / "KeyFix"

        self.settings_file = self.settings_dir / "settings.json"
        self.settings_dir.mkdir(parents=True, exist_ok=True)

    def load_settings(self):
        if not self.settings_file.exists():
            return self.get_default_settings()

        try:
            with open(self.settings_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return self.get_default_settings()

    def save_settings(self, settings_data):
        with open(self.settings_file, "w", encoding="utf-8") as f:
            json.dump(settings_data, f, ensure_ascii=False, indent=4)

    def get_default_settings(self):
        return {
            "theme": "Dark",
            "language": "ukr",
            "hotkeys": "ctrl+alt+c",
            "direction": "ENG_TO_UKR",
            "app_mode": "Open",
            "autorun": True
        }


settings = Settings()