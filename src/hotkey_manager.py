import pyperclip
import subprocess
import platform
import time
from pynput import keyboard


def get_clipboard():
    system = platform.system()
    try:
        if system == "Darwin":  # macOS
            return subprocess.check_output("pbpaste", universal_newlines=True)
        elif system == "Linux":
            return subprocess.check_output("xclip -o -selection clipboard", shell=True, universal_newlines=True)
        else:
            return pyperclip.paste()
    except:
        return ""


def set_clipboard(text):
    system = platform.system()
    try:
        if system == "Darwin":
            p = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
            p.communicate(text.encode("utf-8"))
        elif system == "Linux":
            p = subprocess.Popen(["xclip", "-selection", "clipboard"], stdin=subprocess.PIPE)
            p.communicate(text.encode("utf-8"))
        else:
            pyperclip.copy(text)
    except:
        pass


class HotkeyManager:
    HOTKEY_COMBINATION = '<ctrl>+<alt>+c'
    CONVERSION_DIRECTION = 'ENG_TO_UKR'

    def __init__(self, converter):
        self.controller = keyboard.Controller()
        self.converter = converter
        self.listener = None

    def activate_conversation(self):
        """Копіює → конвертує → вставляє."""

        initial_txt = get_clipboard()

        if not initial_txt:
            return

        converted = self.converter.convert(initial_txt, self.CONVERSION_DIRECTION)

        pyperclip.copy(converted)

        time.sleep(0.05)

        set_clipboard(converted)

    def listening(self):
        self.listener = keyboard.GlobalHotKeys({
            self.HOTKEY_COMBINATION: self.activate_conversation,
        })
        self.listener.start()

    def stop_listener(self):
        if self.listener:
            self.listener.stop()
