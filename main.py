import os, sys, time
import pyautogui

from src.converter import Converter
from src.hotkey_manager import HotkeyManager

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
MAPS_FILE_PATH = os.path.join(ROOT_DIR, 'data', 'map_ukr_eng.json')


def main():
    try:
        converter_core = Converter(MAPS_FILE_PATH)
    except FileNotFoundError:
        print(f"Файл словника не знайдено за шляхом: {MAPS_FILE_PATH}")
        sys.exit(1)

    manager = HotkeyManager(converter_core)
    manager.listening()

    pyautogui.alert("Для конвертаціїї виконайте наступні дії: "
                    "\n1. Виділіть, написаний вами, текст "
                    "\n2. Натисніть комбінацію CTRL+C"
                    "\n3. Натисність комбінацію CTRL+ALT+C"
                    "\n4. Натисніть комбінацію CTRL+V"
                    "\nГОТОВО!", "Instruction")

    print("Виділіть текст та натисніть <ctrl>+<alt>+c для конвертації.")
    print("Натисніть Ctrl+C у цьому вікні, щоб зупинити програму.")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        manager.stop_listener()
        sys.exit(0)


if __name__ == "__main__":
    main()
