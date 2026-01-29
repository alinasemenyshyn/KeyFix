import os, sys, time

from src.converter import Converter
from src.hotkey_manager import HotkeyManager

from src.gui import GUI

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
MAPS_FILE_PATH = os.path.join(ROOT_DIR, 'data', 'map_ukr_eng.json')


def main():
    try:
        converter_core = Converter(MAPS_FILE_PATH)

    except FileNotFoundError:
        print(f"Файл словника не знайдено за шляхом: {MAPS_FILE_PATH}")
        sys.exit(1)

    GUI().mainloop()
    manager = HotkeyManager(converter_core)
    manager.listening()



    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        manager.stop_listener()
        sys.exit(0)


if __name__ == "__main__":
    main()
