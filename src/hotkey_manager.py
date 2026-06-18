"""
Модуль управління гарячими клавішами.
Включає:
1. Логіку відновлення буфера обміну.
2. Захист від неправильних хоткеїв з повідомленням користувачу.
3. Кросплатформні методи.
"""

import platform
import subprocess
import time
import pyperclip
import keyboard
from pynput.keyboard import Key, Controller
from tkinter import messagebox
from settings import Settings


def get_clipboard():
    system = platform.system()
    if system == "Darwin":
        return subprocess.check_output("pbpaste", universal_newlines=True)
    elif system == "Linux":
        return subprocess.check_output("xclip -o -selection clipboard", shell=True, universal_newlines=True)
    else:
        return pyperclip.paste()


def set_clipboard(text):
    system = platform.system()
    if system == "Darwin":
        p = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
        p.communicate(text.encode("utf-8"))
    elif system == "Linux":
        p = subprocess.Popen(["xclip", "-selection", "clipboard"], stdin=subprocess.PIPE)
        p.communicate(text.encode("utf-8"))
    else:
        pyperclip.copy(text)


class HotkeyManager:
    def __init__(self, converter):
        self.settings_loader = Settings()
        self.converter = converter
        self.controller = Controller()
        self.listener = None
        self.system = platform.system()

        if self.system != "Windows":
            messagebox.showwarning(
                "Увага",
                "Гарячі клавіші повністю підтримуються лише на Windows.\n"
                "На macOS та Linux функція може працювати нестабільно."
            )

        self.hotkey_str = "ctrl+alt+c"
        self.direction = "ENG_TO_UKR"

        self._load_config()

    @property
    def CONVERSION_DIRECTION(self):
        return self.direction

    @CONVERSION_DIRECTION.setter
    def CONVERSION_DIRECTION(self, value):
        self.direction = value

    def _load_config(self):
        data = self.settings_loader.load_settings()

        user_hotkeys = data.get("hotkeys", "ctrl+alt+c")

        if not user_hotkeys or len(user_hotkeys) < 2:
            self.hotkey_str = "ctrl+alt+c"
        else:
            # Конвертуємо формат (<ctrl>+<alt>+c) у формат keyboard (ctrl+alt+c)
            converted = user_hotkeys.replace("<", "").replace(">", "")
            self.hotkey_str = converted

        self.direction = data.get("direction", "ENG_TO_UKR")

    def perform_action(self):
        old_clipboard_content = get_clipboard()

        self.controller.release(Key.alt)
        self.controller.release(Key.ctrl)
        self.controller.release(Key.shift)

        time.sleep(0.05)
        set_clipboard("")

        with self.controller.pressed(Key.ctrl):
            self.controller.tap('c')

        time.sleep(0.2)

        selected_text = get_clipboard()

        try:
            new_text = self.converter.convert(selected_text, self.direction)
        except:
            new_text = self.converter.convert(selected_text)

        if not selected_text or new_text == selected_text:
            if old_clipboard_content:
                set_clipboard(old_clipboard_content)
            return

        set_clipboard(new_text)
        time.sleep(0.1)

        with self.controller.pressed(Key.ctrl):
            self.controller.tap('v')

        time.sleep(0.25)

        if old_clipboard_content:
            set_clipboard(old_clipboard_content)
        else:
            set_clipboard("")

    def listening(self):
        self.stop_listener()
        self._load_config()

        try:
            keyboard.add_hotkey(self.hotkey_str, self.perform_action)
            self.listener = True
        except Exception as e:
            messagebox.showwarning(
                "Помилка налаштувань",
                f"Гаряча клавіша '{self.hotkey_str}' є некоректною!\n\n"
                "Буде використано стандартну комбінацію:\n"
                "ctrl+alt+c\n\n"
                "Будь ласка, перевірте налаштування."
            )
            self.hotkey_str = "ctrl+alt+c"
            keyboard.add_hotkey(self.hotkey_str, self.perform_action)
            self.listener = True

    def update_hotkey(self, new_val=None):
        self.listening()

    def stop_listener(self):
        try:
            keyboard.remove_all_hotkeys()
        except Exception:
            pass
        self.listener = None