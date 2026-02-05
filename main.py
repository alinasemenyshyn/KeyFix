"""
Головний модуль запуску додатку.

Ініціалізує:
- Конвертер тексту
- GUI інтерфейс
- Менеджер гарячих клавіш
- System tray іконку
"""

import os
import threading
from pathlib import Path
from PIL import Image
import pystray
from pystray import MenuItem as item

from src.converter import Converter
from src.hotkey_manager import HotkeyManager
from src.gui import GUI
from settings import Settings

# Шляхи до ресурсів
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
MAPS_FILE_PATH = os.path.join(ROOT_DIR, 'data', 'map_ukr_eng.json')
ICON_PATH = Path(ROOT_DIR) / 'data' / 'img' / 'icon.png'


def main():
    """Головна функція запуску додатку."""

    # Ініціалізація конвертера з словником клавіатури
    converter_core = Converter(MAPS_FILE_PATH)

    # Створення GUI та менеджера гарячих клавіш
    app = GUI()
    manager = HotkeyManager(converter_core)
    app.hotkey_manager = manager
    settings_loader = Settings()
    settings = settings_loader.load_settings()

    # Запуск слухача гарячих клавіш
    manager.listening()

    def show_tray():
        """Показує вікно додатку з system tray."""
        if app.app_work_var.get() == "close":
            app.close_app()
        else:
            app.deiconify()
            app.lift()

    def quit_tray(icon):
        """Повністю закриває додаток."""
        icon.stop()
        manager.stop_listener()
        app.quit()

    # Меню system tray
    tray_menu = pystray.Menu(
        item('Показати', show_tray, default=True),
        item('Вийти', quit_tray)
    )

    # Створення іконки в system tray
    if ICON_PATH.exists():
        image = Image.open(ICON_PATH)
        tray_icon = pystray.Icon("KeyFix", image, settings.get("hotkeys", "<ctrl>+<alt>+c") , tray_menu)
        tray_thread = threading.Thread(target=tray_icon.run, daemon=True)
        tray_thread.start()
        app.tray_icon = tray_icon

    # Заборона закриття вікна (тільки згортання)
    app.protocol("WM_DELETE_WINDOW", app.withdraw)

    # Запуск GUI
    app.mainloop()


if __name__ == "__main__":
    main()