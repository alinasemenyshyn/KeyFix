import platform, subprocess, time, pyperclip
from pynput import keyboard
from settings import Settings

def get_clipboard():
    system = platform.system()
    if system == "Darwin":  # macOS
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
        settings = self.settings_loader.load_settings()

        self.controller = keyboard.Controller()
        self.converter = converter

        self.HOTKEY_COMBINATION = settings.get("hotkeys", "<ctrl>+<alt>+c")
        self.CONVERSION_DIRECTION = settings.get("direction", "ENG_TO_UKR")
        self.listener = None

    def update_hotkey(self, new_hotkey):
        """Цей метод викликає GUI, щоб змінити хоткей на льоту"""
        if new_hotkey == self.HOTKEY_COMBINATION:
            return

        self.stop_listener()
        self.HOTKEY_COMBINATION = new_hotkey
        self.listening()

    def activate_conversation(self):
        """Магія конвертації з захистом від затиснутих клавіш"""

        self.controller.release(keyboard.Key.alt)
        self.controller.release(keyboard.Key.alt_l)
        self.controller.release(keyboard.Key.alt_r)
        self.controller.release(keyboard.Key.ctrl)
        self.controller.release(keyboard.Key.shift)
        time.sleep(0.05)

        old_clipboard = get_clipboard()
        set_clipboard("")
        time.sleep(0.05)

        with self.controller.pressed(keyboard.Key.ctrl):
            self.controller.tap('c')

        time.sleep(0.25)

        selected_text = get_clipboard()

        if not selected_text:
            set_clipboard(old_clipboard)
            return

        converted = self.converter.convert(selected_text, self.CONVERSION_DIRECTION)

        if converted == selected_text:
            return

        set_clipboard(converted)
        time.sleep(0.1)

        with self.controller.pressed(keyboard.Key.ctrl):
            self.controller.tap('v')

    def listening(self):
        if not self.HOTKEY_COMBINATION:
            return

        self.listener = keyboard.GlobalHotKeys({
            self.HOTKEY_COMBINATION: self.activate_conversation,
        })
        self.listener.start()

    def stop_listener(self):
        self.listener.stop()