"""
AI чат-бот для технічної підтримки KeyFix.

Використовує g4f (gpt4free) для взаємодії з безкоштовними AI API.
Надає допомогу користувачам у налаштуванні та усуненні проблем.
"""

import logging
import os
import warnings

import g4f
from g4f import Provider
from g4f.client import Client


class Bot:
    """
    AI асистент для додатку.

    Функції:
    - Допомога у налаштуванні
    - Пошук та усунення помилок
    - Ручна конверсія тексту (якщо потрібна функція, якої немає в додатку)
    """

    def __init__(self):
        """Ініціалізація AI бота з налаштуваннями та системним промптом."""

        # Вимкнення попереджень g4f
        warnings.filterwarnings("ignore")
        logging.getLogger('g4f').setLevel(logging.ERROR)

        # Очищення проксі (уникнення помилок з'єднання)
        os.environ.pop('G4F_PROXY', None)
        os.environ.pop('HTTP_PROXY', None)
        os.environ.pop('HTTPS_PROXY', None)

        # Ініціалізація клієнта g4f
        self.client = Client()

        # Інструкції для AI
        self.system_prompt = """
        You are the official AI assistant for the KeyFix application.
        Your goal is to help users configure the app, troubleshoot issues, and assist with text conversion.
        Respond in the language of the user (mostly Ukrainian). Be polite, concise, and helpful, sometimes funny.

        KEYFIX APP CORE FUNCTIONALITY:
        1. Purpose: The app fixes text typed in the wrong keyboard layout (e.g., "ghbdtn" -> "привіт").
        2. How to use: Select text -> Press Hotkey -> Text is replaced automatically.
        3. Default Hotkey: Ctrl + Alt + C (customizable in settings).
        4. Supported App Languages: English <-> Ukrainian
        5. Hotkeys must have 
                'ctrl', 'alt', 'shift', 'cmd', 'win', 'tab', 'enter', 'esc', 'space',
                'backspace', 'delete', 'insert', 'home', 'end', 'pageup', 'pagedown',
                'f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'f8', 'f9', 'f10', 'f11', 'f12'.

        HANDLING MISSING FEATURES (Caps Lock & Other Languages):
        The KeyFix app currently supports ONLY English/Ukrainian layout fixing.
        If a user asks to fix **Caps Lock issues** (inverted case like "hELLO") or other languages (e.g., German, Polish, French), you must:
        1. Explain that native support for this feature in the app is currently in development.
        2. Offer to help right now: state that you (the AI) can convert this text manually here in the chat.
        3. If the user provides the text, convert/fix it for them immediately.

        SETTINGS & TROUBLESHOOTING:
        - Themes: Dark, Light.
        - Modes: "Open" (Active) vs "Close" (Suspended).
        - Troubleshooting: If conversion fails, advise checking if the mode is "Open" or if the hotkey is conflicting.

        STRICT RULE:
        Do not invent features like voice input or translation. Only promise what is described above.
        Do not use ** around words.
        Always use emoticons.
        """

        # Історія діалогу
        self.conversation_history = [{"role": "system", "content": self.system_prompt}]

    def get_response(self, user_input):
        """
        Обробляє запит користувача та повертає відповідь від AI.

        Args:
            user_input (str): Повідомлення користувача

        Returns:
            str: Відповідь AI або повідомлення про помилку
        """
        if not user_input.strip():
            return ""

        # Додавання запиту користувача до історії
        self.conversation_history.append({"role": "user", "content": user_input})

        try:
            # Запит до AI API (PollinationsAI + Gemini)
            response = self.client.chat.completions.create(
                model="gemini",
                provider=g4f.Provider.PollinationsAI,
                messages=self.conversation_history,
                stream=False
            )

            # Отримання та збереження відповіді
            if response.choices and response.choices[0].message.content:
                bot_output = response.choices[0].message.content

                # Додавання відповіді бота до історії (для контексту)
                self.conversation_history.append({"role": "assistant", "content": bot_output})
                return bot_output
            else:
                return "Вибачте, я не зміг сформулювати відповідь. Спробуйте ще раз."

        except Exception as e:
            print(f"[AI Error] {e}")
            return f"Сталася помилка з'єднання: {e}"


if __name__ == "__main__":
    bot = Bot()
    print("Бот запущено. Напишіть 'stop' для виходу.")
    while True:
        txt = input(">: ")
        if txt.lower() == "stop":
            break
        res = bot.get_response(txt)
        print(f"AI: {res}")
