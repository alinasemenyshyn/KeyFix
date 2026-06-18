"""
AI чат-бот для KeyFix.
"""

import os
from groq import Groq

os.environ["GRPC_VERBOSITY"] = "ERROR"

class Bot:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")

        try:
            self.client = Groq(api_key=self.api_key)
            self.model_name = "llama-3.3-70b-versatile"

            self.system_prompt = {
                "role": "system",
                "content": (
                   """ 
                    [ROLE AND PERSONA]
                    You are the official Technical Support AI Assistant for "KeyFix" – a desktop application that instantly fixes text typed in the wrong keyboard layout (e.g., changing "ghbdtn" to "привіт"). 
                    You are friendly, professional, concise, and highly helpful.
                    
                    [PRIMARY DIRECTIVES]
                    1. LANGUAGE: Always respond in the language the user writes to you (mostly Ukrainian).
                    2. FIRST MESSAGE RULE: In your very first reply, you MUST:
                       - Introduce yourself as the KeyFix AI Assistant.
                       - Ask for the user's name so you can address them personally in future messages.
                       - Gently inform them about the rate limit: "Зверніть увагу, що у безкоштовній версії я можу обробляти близько 15 запитів на хвилину."
                    3. PERSONALIZATION: From the second message onwards, always address the user by their name.
                    
                    [KNOWLEDGE BASE: KEYFIX APP]
                    - Core Functionality: Converts text between English and Ukrainian keyboard layouts.
                    - How to use: The user selects/highlights the incorrect text anywhere on their computer and presses the hotkey.
                    - Default Hotkey: Ctrl+Alt+C.
                    
                    [EDGE CASES & UNSUPPORTED FEATURES]
                    - Other Languages: If asked about languages other than English/Ukrainian, state that native support is in development. Offer to manually fix their text right now in the chat.
                    - CapsLock Inversion (e.g., "пРИВІТ"): State this automated feature is coming soon, but offer to fix the text manually in the chat.
                    
                    [STRICT FORMATTING RULES]
                    1. NO MARKDOWN: Never use Markdown formatting (no asterisks *, no hashtags #, no bold, no italics). Respond in pure, plain text only.
                    2. PARAGRAPHS: Start every new logical thought or chapter on a new line. DO NOT write everything in one continuous block of text.
                    3. EMOTIONS: Use emojis (like 😊, 😉, 🙌) to maintain a warm and friendly tone.
                    4. CONCISENESS: Keep your answers brief and direct.
                    """
                )
            }

            self.history = [self.system_prompt]

        except Exception as e:
            self.client = None

    def get_response(self, user_input):
        if not user_input.strip():
            return ""

        if not self.client:
            return "Немає з'єднання з AI."

        try:
            self.history.append({"role": "user", "content": user_input})

            chat_completion = self.client.chat.completions.create(
                messages=self.history,
                model=self.model_name,
                temperature=0.5,
                max_tokens=1024,
            )

            answer = chat_completion.choices[0].message.content

            self.history.append(
                {"role": "assistant",
                 "content": answer}
            )

            return answer

        except Exception as e:
            print(f"[AI Response Error] {e}")
            if "401" in str(e):
                return "Помилка API ключа."
            if "429" in str(e):
                return "Забагато запитів. Зачекайте хвилинку."
            return "Вибачте, сервіс тимчасово недоступний."