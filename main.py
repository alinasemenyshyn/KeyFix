import sys
import os
import threading
import webbrowser
import requests
import pystray
from tendo.singleton import SingleInstance, SingleInstanceException
from PIL import Image
from pystray import MenuItem as item
from tkinter import messagebox

from src.gui import GUI
from src.converter import Converter
from src.hotkey_manager import HotkeyManager

UPDATE_URL = "https://gist.githubusercontent.com/alinasemenyshyn/94c3fb46efe8130fd9e89b24e7721a0c/raw/version.txt"
CURRENT_VERSION = "1.3"

def check_updates():
    r = requests.get(UPDATE_URL, timeout=5)
    if r.status_code == 200:
        data = r.json()
        if data.get("version", "0.0") > CURRENT_VERSION:
            if messagebox.askyesno("Оновлення", "Є нова версія! Завантажити?"):
                webbrowser.open(data.get("url"))


desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")

def main():
    try:
        me = SingleInstance()
    except SingleInstanceException:
        sys.exit(0)

    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
        exe_dir = os.path.dirname(sys.executable)
        os.chdir(exe_dir)
    else:
        base_path = os.path.abspath(".")

    maps_path = os.path.join(base_path, "data", "map_ukr_eng.json")

    icon_path = os.path.join(base_path, "data", "img", "icon.png")
    if not os.path.exists(icon_path):
        icon_path = os.path.join(base_path, "icon.ico")

    converter = Converter(maps_path)
    manager = HotkeyManager(converter)

    app = GUI()
    app.hotkey_manager = manager
    threading.Thread(target=check_updates, daemon=True).start()

    def show():
        app.deiconify()
        app.lift()

    def quit_app(icon):
        icon.stop()
        manager.stop_listener()
        app.quit()
        sys.exit()

    if os.path.exists(icon_path):
        image = Image.open(icon_path)
    else:
        image = Image.new('RGB', (64, 64), 'red')

    tray = pystray.Icon("KeyFix", image, "KeyFix", menu=pystray.Menu(
        item('Відкрити', show, default=True),
        item('Перевірити оновлення', check_updates),
        item('Вихід', quit_app)
    ))

    threading.Thread(target=tray.run, daemon=True).start()

    app.withdraw()
    app.mainloop()


if __name__ == "__main__":
    main()