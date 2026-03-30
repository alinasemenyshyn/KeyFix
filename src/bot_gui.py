"""
GUI для AI чат-бота.

Реалізує:
- Вікно чату
- Відправку та отримання повідомлень
- Адаптацію до темної/світлої теми
"""

import threading
import tkinter as tk
from tkinter import scrolledtext

from PIL import Image, ImageTk, ImageDraw

from src.ai_chat_bot import Bot


class Bot_GUI(tk.Label):
    """
    Графічний інтерфейс AI чат-бота.

    Наслідується від tk.Label, щоб мати фон у вигляді хмаринки.
    """

    def __init__(self, parent, width=350, height=250, bg_color="#000000", **kwargs):
        super().__init__(parent, **kwargs)

        self.ai_bot = Bot()

        # Параметри вікна
        self.window_width = width
        self.window_height = height
        self.bg_color = bg_color
        self.radius = 30
        self.tail_size = 20
        self.window_color = "#8E2DE2"
        self.text_color = "white"
        self.photo = None

        self.config(borderwidth=0, highlightthickness=0, bg=self.bg_color)

        self.container = tk.Frame(self, bg=self.window_color, borderwidth=0, highlightthickness=0)

        self.chat_area = None
        self.input_field = None
        self.send_btn = None

        self._draw_window()
        self.create_widgets()

    def _draw_window(self):
        """
        Малює вікно з хвостиком за допомогою PIL.
        """
        w = self.window_width
        h = self.window_height

        bg_rgb = self.winfo_rgb(self.bg_color)
        pil_bg_color = (bg_rgb[0] // 256, bg_rgb[1] // 256, bg_rgb[2] // 256)

        scale = 3
        ws, hs = w * scale, h * scale
        r = self.radius * scale
        tail = self.tail_size * scale

        # Створення зображення
        image = Image.new('RGB', (ws, hs), pil_bg_color)
        draw = ImageDraw.Draw(image)

        draw.rounded_rectangle([(0, tail), (ws, hs)], radius=r, fill=self.window_color)
        tail_points = [(ws - r * 3, tail), (ws - r, tail), (ws, 0)]
        draw.polygon(tail_points, fill=self.window_color)

        image = image.resize((w, h), Image.Resampling.LANCZOS)
        self.photo = ImageTk.PhotoImage(image)
        # noinspection PyTypeChecker
        self.config(image=self.photo)

    def create_widgets(self):
        """Створює всі елементи інтерфейсу чату."""

        # Розміщення контейнера всередині вікна
        self.container.place(x=15, y=self.tail_size + 15,
                             width=self.window_width - 30,
                             height=self.window_height - self.tail_size - 35)

        header = tk.Frame(self.container, bg=self.window_color, height=20)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="AI Assistant (◕‿◕)",
            bg=self.window_color,
            fg=self.text_color,
            font=("Wendy One", 12, "bold")
        )
        title.pack(side=tk.LEFT, pady=0.5)

        close_btn = tk.Button(
            header,
            text="✕",
            bg=self.window_color,
            fg=self.text_color,
            font=("Wendy One", 14, "bold"),
            borderwidth=0,
            activebackground="#7B24C7",
            activeforeground=self.text_color,
            cursor="hand2",
            command=self.close_chat
        )
        close_btn.pack(side=tk.RIGHT, pady=0.5)

        # Для вводу
        input_container = tk.Frame(self.container, bg=self.window_color)
        input_container.pack(fill=tk.X, side=tk.BOTTOM, pady=(0, 10))

        input_wrapper = tk.Frame(
            input_container,
            bg="#2A2A2A",
            highlightthickness=1,
            highlightbackground="#555555",
            highlightcolor="#FFFFFF"
        )
        input_wrapper.pack(fill=tk.X, padx=0, ipady=1)

        # Кнопка відправки (стрілка)
        self.send_btn = tk.Button(
            input_wrapper,
            text="➤",
            bg="#2A2A2A",
            fg="#8E2DE2",
            font=("Wendy One", 11, "bold"),
            borderwidth=0,
            highlightthickness=0,
            activebackground="#2A2A2A",
            activeforeground="#7B24C7",
            cursor="hand2",
            width=3,
            command=self.send_message
        )
        self.send_btn.pack(side=tk.RIGHT, padx=5, pady=5)

        # Поле вводу повідомлення
        self.input_field = tk.Entry(
            input_wrapper,
            bg="#2A2A2A",
            fg="white",
            font=("Wendy One", 9),
            borderwidth=0,
            highlightthickness=0,
            insertbackground=self.text_color
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=8)

        # Область повідомлень
        self.chat_area = scrolledtext.ScrolledText(
            self.container,
            wrap=tk.WORD,
            bg="#1A1A1A",
            fg=self.text_color,
            font=("Wendy One", 9),
            borderwidth=0,
            highlightthickness=0,
            state=tk.DISABLED,
            spacing1=5,
            spacing3=5,
            padx=5,
            pady=5
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

        self.add_bot_message("Привіт! \nЧим можу допомогти?")

    def close_chat(self):
        """Закриває вікно чату (ховає його)."""
        self.place_forget()

    def send_message(self):
        """Обробляє відправку повідомлення користувачем."""
        message = self.input_field.get().strip()
        if not message:
            return

        self.add_user_message(message)
        self.input_field.delete(0, tk.END)
        self.process_ai_response(message)

    def add_user_message(self, message):
        """
        Додає повідомлення користувача у чат (з правої сторони).
        """
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.insert(tk.END, "\n")
        self.chat_area.insert(tk.END, f"{message}\n", "user_msg")
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)

        # Стилізація повідомлення користувача (темний фон, справа)
        self.chat_area.tag_config(
            "user_msg",
            foreground=self.text_color,
            background="#4A4A4A",
            lmargin1=60,
            lmargin2=60,
            rmargin=5,
            spacing1=3,
            spacing3=3,
            justify=tk.RIGHT
        )

    def add_bot_message(self, message):
        """
        Додає повідомлення бота у чат (з лівої сторони).
        """
        self.chat_area.config(state=tk.NORMAL)
        self.chat_area.insert(tk.END, "\n")
        self.chat_area.insert(tk.END, f"{message}\n", "bot_msg")
        self.chat_area.config(state=tk.DISABLED)
        self.chat_area.see(tk.END)

        # Стилізація повідомлення бота (світліший фон, зліва)
        self.chat_area.tag_config(
            "bot_msg",
            foreground=self.text_color,
            background="#2D2D2D",
            lmargin1=5,
            lmargin2=5,
            rmargin=60,
            spacing1=3,
            spacing3=3,
            justify=tk.LEFT
        )

    def process_ai_response(self, user_message):
        """
        Обробляє запит до AI у фоновому потоці.
        """

        def run_request():
            # Отримання відповіді від AI
            ai_answer = self.ai_bot.get_response(user_message)

            self.after(0, lambda: self.add_bot_message(ai_answer))

        threading.Thread(target=run_request, daemon=True).start()

    def update_theme(self, is_dark, new_bg_color):
        """
        Оновлює тему чату (темна/світла).
        """
        # Підбір кольорів залежно від теми
        if is_dark:
            self.window_color = "#8E2DE2"
            chat_bg = "#1A1A1A"
            input_bg = "#2A2A2A"
        else:
            self.window_color = "#7B24C7"
            chat_bg = "#FFFFFF"
            input_bg = "#F5F5F5"

        self.bg_color = new_bg_color
        self.config(bg=self.bg_color)

        # Перемалювання вікна
        self._draw_window()

        # Оновлення кольорів всіх елементів
        if self.container:
            self.container.config(bg=self.window_color)

            # Одразу фільтруємо тільки фрейми всередині контейнера
            for frame in (w for w in self.container.winfo_children()
                          if isinstance(w, tk.Frame)):
                frame.config(bg=self.window_color)

                # Перебираємо віджети всередині знайденого фрейму
                for widget in frame.winfo_children():
                    if isinstance(widget, tk.Frame):
                        widget.config(bg=input_bg)
                        for w in widget.winfo_children():
                            if isinstance(w, tk.Entry):
                                w.config(bg=input_bg)
                        
        # Оновлення кольорів області чату та поля вводу
        if self.chat_area:
            self.chat_area.config(bg=chat_bg)

        if self.send_btn:
            self.send_btn.config(bg="#7B24C7", fg="white")

        if self.input_field:
            self.input_field.config(
                fg="white" if is_dark else "#333333"
            )