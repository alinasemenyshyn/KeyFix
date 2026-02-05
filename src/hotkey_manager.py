"""
Модуль управління гарячими клавішами для конверсії тексту.

Відповідає за:
- Перехоплення гарячих клавіш
- Копіювання виділеного тексту
- Конверсію та вставку назад
- Роботу з буфером обміну на різних ОС
"""

import platform
import subprocess
import time
import pyperclip
from pynput import keyboard
from settings import Settings


def get_clipboard():
    """
    Отримує текст з буфера обміну (кросплатформно).

    Returns:
        str: Текст з буфера обміну
    """
    system = platform.system()
    if system == "Darwin":  # macOS
        return subprocess.check_output("pbpaste", universal_newlines=True)
    elif system == "Linux":
        return subprocess.check_output("xclip -o -selection clipboard", shell=True, universal_newlines=True)
    else:  # Windows
        return pyperclip.paste()


def set_clipboard(text):
    """
    Записує текст в буфер обміну (кросплатформно).

    Args:
        text (str): Текст для запису
    """
    system = platform.system()
    if system == "Darwin":  # macOS
        p = subprocess.Popen(["pbcopy"], stdin=subprocess.PIPE)
        p.communicate(text.encode("utf-8"))
    elif system == "Linux":
        p = subprocess.Popen(["xclip", "-selection", "clipboard"], stdin=subprocess.PIPE)
        p.communicate(text.encode("utf-8"))
    else:  # Windows
        pyperclip.copy(text)


class HotkeyManager:
    """
    Менеджер гарячих клавіш для автоматичної конверсії виділеного тексту.

    Працює у фоновому режимі, перехоплює комбінацію клавіш,
    конвертує виділений текст та вставляє результат.
    """

    def __init__(self, converter):
        """
        Ініціалізація менеджера з конвертером та налаштуваннями.

        Args:
            converter (Converter): Екземпляр конвертера тексту
        """
        # Завантаження налаштувань
        self.settings_loader = Settings()
        settings = self.settings_loader.load_settings()

        # Контролер клавіатури для симуляції натискань
        self.controller = keyboard.Controller()
        self.converter = converter

        # Поточна комбінація клавіш (наприклад, <ctrl>+<alt>+c)
        self.HOTKEY_COMBINATION = settings.get("hotkeys", "<ctrl>+<alt>+c")

        # Напрямок конверсії (ENG_TO_UKR або UKR_TO_ENG)
        self.CONVERSION_DIRECTION = settings.get("direction", "ENG_TO_UKR")

        # Слухач клавіатури (ініціалізується в listening())
        self.listener = None

    def update_hotkey(self, new_hotkey):
        """
        Оновлює гарячу клавішу одразу без перезапуску додатку.

        Args:
            new_hotkey (str): Нова комбінація клавіш (формат: <ctrl>+<alt>+c)
        """
        # Якщо хоткей не змінився, нічого не робимо
        if new_hotkey == self.HOTKEY_COMBINATION:
            return

        # Перезапуск слухача з новим хоткеєм
        self.stop_listener()
        self.HOTKEY_COMBINATION = new_hotkey
        self.listening()

    def activate_conversation(self):
        """
        Головна логіка конверсії виділеного тексту.

        Виконує:
        1. Звільнення службових клавіш
        2. Копіювання виділеного тексту (Ctrl+C)
        3. Конверсію через Converter
        4. Вставку результату (Ctrl+V)
        """
        # Звільнення всіх модифікаторів (захист від залипання)
        self.controller.release(keyboard.Key.alt)
        self.controller.release(keyboard.Key.alt_l)
        self.controller.release(keyboard.Key.alt_r)
        self.controller.release(keyboard.Key.ctrl)
        self.controller.release(keyboard.Key.shift)
        time.sleep(0.05)

        # Збереження старого вмісту буфера обміну
        old_clipboard = get_clipboard()
        set_clipboard("")
        time.sleep(0.05)

        # Копіювання виділеного тексту (Ctrl+C)
        with self.controller.pressed(keyboard.Key.ctrl):
            self.controller.tap('c')

        time.sleep(0.25)

        # Отримання скопійованого тексту
        selected_text = get_clipboard()

        # Якщо нічого не виділено, відновлюємо старий буфер
        if not selected_text:
            set_clipboard(old_clipboard)
            return

        # Конверсія тексту
        converted = self.converter.convert(selected_text, self.CONVERSION_DIRECTION)

        # Якщо текст не змінився, нічого не вставляємо
        if converted == selected_text:
            return

        # Запис сконвертованого тексту в буфер
        set_clipboard(converted)
        time.sleep(0.1)

        # Вставка тексту (Ctrl+V)
        with self.controller.pressed(keyboard.Key.ctrl):
            self.controller.tap('v')

    def listening(self):
        """
        Запускає слухач гарячих клавіш у фоновому режимі.
        """
        if not self.HOTKEY_COMBINATION:
            return

        # Створення слухача з поточною комбінацією
        self.listener = keyboard.GlobalHotKeys({
            self.HOTKEY_COMBINATION: self.activate_conversation,
        })
        self.listener.start()

    def stop_listener(self):
        """
        Зупиняє слухач гарячих клавіш (при зміні хоткея або закритті додатку).
        """
        if self.listener:
            self.listener.stop()