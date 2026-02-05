import tkinter as tk
from pathlib import Path
from tkinter import ttk

from PIL import Image, ImageTk

from settings import Settings
from src.bot_gui import Bot_GUI


class GUI(tk.Tk):
    """
    Графічне вікно додатку.

    Відповідає за:
    - Інтерфейс користувача (налаштування, чат)
    - Перемикання тем (темна/світла)
    - Збереження та завантаження налаштувань
    - Управління режимами роботи (активний/призупинений)
    """

    def __init__(self):
        """Ініціалізація головного вікна та всіх компонентів."""
        super().__init__()
        self.title("KeyFix")
        self.geometry("1440x700+50+50")
        self.resizable(width=True, height=True)
        self.config(bg='#010101')

        # Менеджер гарячих клавіш (ініціалізується ззовні)
        self.hotkey_manager = None

        # Завантаження налаштувань
        self.settings = Settings()
        self.settings_data = self.settings.load_settings()

        # AI чат-бот
        self.chat_window = Bot_GUI(self)

        # Змінні для збереження поточних налаштувань
        self.themes_var = tk.StringVar(value=self.settings_data.get("theme", "Dark"))
        self.app_work_var = tk.StringVar(value=self.settings_data.get("app_mode", "Open"))

        # Шлях до зображень
        self.img_path = Path(__file__).parent.parent / "data" / "img"
        self.notification_window = None

        # Ініціалізація віджетів
        self.conversion_label = None
        self.current_hotkey = None
        self.change_htk_button = None
        self.main_photo_label = None
        self.app_sett_label = None
        self.radio_frame_theme = None
        self.radio_frame_work = None
        self.modes_label = None
        self.app_work_label = None
        self.rb_dark = None
        self.rb_light = None
        self.rb_close = None
        self.rb_open = None
        self.instruction_button = None
        self.help_img = None
        self.source_btn = None
        self.target_btn = None

        # Завантаження іконок
        self.faq_icon_photo = self.load_image("faq.png", (400, 400))
        main_app_icon = self.load_image("icon.png", (400, 350))
        # noinspection PyTypeChecker
        self.iconphoto(False, main_app_icon)

        # Створення інтерфейсу
        self.left_side()
        self.central()
        self.right_side()
        self.default_theme()

        # Заборона закриття вікна (тільки згортання)
        self.protocol("WM_DELETE_WINDOW", self.withdraw)

    @staticmethod
    def place_pixel(widget, x, y, w=None, h=None):
        """
        Розміщує віджет у відносних координатах (пікселі перетворюються в відсотки).

        Args:
            widget: Віджет для розміщення
            x: X координата (в пікселях для 1440x700)
            y: Y координата (в пікселях для 1440x700)
            w: Ширина (за бажанням)
            h: Висота (за бажанням)
        """
        design_width = 1440
        design_height = 700
        rel_x = x / design_width
        rel_y = y / design_height
        rel_w = (w / design_width) if w else None
        rel_h = (h / design_height) if h else None
        widget.place(relx=rel_x, rely=rel_y, relwidth=rel_w, relheight=rel_h)

    def load_image(self, file_name, size=None):
        """
        Завантажує зображення з папки img/.

        Args:
            file_name: Ім'я файлу
            size: Розмір (ширина, висота) або None

        Returns:
            ImageTk.PhotoImage або None якщо помилка
        """
        path = self.img_path / file_name
        img = Image.open(path)
        if size:
            img = img.resize(size, Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img, master=self)

    def default_theme(self):
        """Застосовує темну або світлу тему до всіх елементів інтерфейсу."""
        mode = self.themes_var.get()

        # Визначення кольорів залежно від теми
        if mode == "Light":
            bg_color = "#EBEBEB"
            fg_text = "#333333"
            fg_secondary = "#555555"
            entry_bg = "#FFFFFF"
            border_color = "#AAAAAA"
            active_border = "#000000"
            btn_bg = "#D6D6D6"
            btn_fg = "#000000"
            is_dark = False
        else:  # Dark
            bg_color = "#010101"
            fg_text = "white"
            fg_secondary = "#808080"
            entry_bg = "#151515"
            border_color = "#808080"
            active_border = "white"
            btn_bg = "#151515"
            btn_fg = "#808080"
            is_dark = True

        # Застосування кольорів
        self.config(bg=bg_color)

        # Налаштування стилю Combobox
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "TCombobox",
            fieldbackground=entry_bg,
            background=bg_color,
            foreground=fg_secondary,
            arrowcolor=fg_text,
            bordercolor=border_color,
            darkcolor=bg_color,
            lightcolor=bg_color
        )
        style.map('TCombobox',
                  fieldbackground=[('readonly', entry_bg)],
                  selectbackground=[('readonly', entry_bg)],
                  selectforeground=[('readonly', fg_secondary)],
                  arrowcolor=[('readonly', fg_text)])

        # Налаштування випадаючого списку
        self.option_add('*TCombobox*Listbox.background', entry_bg)
        self.option_add('*TCombobox*Listbox.foreground', fg_secondary)
        self.option_add('*TCombobox*Listbox.selectBackground', border_color)
        self.option_add('*TCombobox*Listbox.selectForeground', fg_text)
        self.option_add('*TCombobox*Listbox.font', ("Wendy One", 12))

        # Оновлення всіх віджетів
        self.conversion_label.config(bg=bg_color, fg=fg_text)
        self.current_hotkey.config(
            bg=entry_bg,
            fg=fg_secondary,
            insertbackground=fg_text,
            highlightbackground=border_color,
            highlightcolor=active_border
        )
        self.change_htk_button.config(
            bg=btn_bg,
            fg=btn_fg,
            activebackground=bg_color,
            activeforeground=fg_text
        )
        self.main_photo_label.config(bg=bg_color)
        self.app_sett_label.config(bg=bg_color, fg=fg_text)
        self.radio_frame_theme.config(bg=bg_color, highlightbackground=border_color)
        self.radio_frame_work.config(bg=bg_color, highlightbackground=border_color)
        self.modes_label.config(bg=bg_color, fg=fg_secondary)
        self.app_work_label.config(bg=bg_color, fg=fg_secondary)

        for radiobutton in [self.rb_dark, self.rb_light, self.rb_close, self.rb_open]:
            radiobutton.config(
                bg=bg_color,
                activebackground=bg_color,
                selectcolor=border_color
            )

        self.instruction_button.config(
            bg=btn_bg,
            fg=btn_fg,
            activebackground=bg_color,
            activeforeground=fg_text
        )
        self.help_img.config(bg=bg_color, activebackground=bg_color)

        # Оновлення теми чату
        self.chat_window.update_theme(is_dark=is_dark, new_bg_color=bg_color)

    def open_additional_window(self, content=None, button_text="Close", button_command=None):
        """
        Відкриває додаткове вікно (інструкція або повідомлення).

        Args:
            content: Текст для відображення
            button_text: Текст на кнопці
            button_command: Функція для виконання при натисканні

        Returns:
            Toplevel вікно
        """
        additional_window = tk.Toplevel(self)
        additional_window.title("KeyFix")
        additional_window.geometry("540x540+464+148")
        # noinspection PyTypeChecker
        additional_window.iconphoto(False, self.faq_icon_photo)

        # Підбір кольорів залежно від теми
        bg = self.cget("bg")
        additional_window.config(bg=bg)
        fg = "black" if bg != "#010101" else "#808080"

        # Текст повідомлення
        txt = tk.Label(
            additional_window,
            text=content,
            bg=bg,
            fg=fg,
            font=("Wendy One", 14),
            justify="center"
        )
        txt.place(relx=0.5, rely=0.4, anchor="center")

        # Кнопка
        if button_command is None:
            button_command = additional_window.destroy

        tk.Button(
            additional_window,
            text=button_text,
            command=button_command,
            font=("Wendy One", 12),
            bg="#8E2DE2",
            fg="white",
            activebackground=bg,
            padx=20,
            pady=5
        ).place(relx=0.5, rely=0.7, anchor="center")

        additional_window.protocol("WM_DELETE_WINDOW", additional_window.destroy)
        return additional_window

    def open_chat(self):
        """Відкриває/закриває вікно AI чату."""
        if self.chat_window.winfo_ismapped():
            self.chat_window.place_forget()
        else:
            self.chat_window.place(relx=1.0, rely=1.0, anchor="se", x=-30, y=-30)
            self.chat_window.lift()

    def left_side(self):
        """Створює ліву панель (вибір мов, гаряча клавіша)."""
        # Заголовок "Conversation"
        self.conversion_label = tk.Label(
            self,
            text="Conversation",
            borderwidth=0,
            font=("Cabin", 30)
        )
        self.place_pixel(self.conversion_label, 90, 168)

        def on_combo_select(event):
            """Зберігає налаштування при виборі мови."""
            event.widget.selection_clear()
            self.save_current_settings()

        # Вибір початкової мови
        self.source_btn = ttk.Combobox(
            self,
            values=(" Source Language", "English", "Ukrainian"),
            font=("Wendy One", 12),
            state="readonly"
        )
        self.source_btn.current(0)
        self.place_pixel(self.source_btn, 90, 248, 313, 37)
        self.source_btn.bind("<<ComboboxSelected>>", on_combo_select)

        # Вибір цільової мови
        self.target_btn = ttk.Combobox(
            self,
            values=(" Target Language", "English", "Ukrainian"),
            font=("Wendy One", 12),
            state="readonly"
        )
        self.target_btn.current(0)
        self.place_pixel(self.target_btn, 90, 307, 313, 37)

        # Завантаження збережених налаштувань
        self.source_btn.set(self.settings_data.get("source_language", " Source Language"))
        self.target_btn.set(self.settings_data.get("target_language", " Target Language"))
        self.target_btn.bind("<<ComboboxSelected>>", on_combo_select)

        # Поле введення гарячої клавіші
        self.current_hotkey = tk.Entry(
            self,
            font=("Wendy One", 12),
            highlightthickness=2,
            highlightbackground="#808080",
            highlightcolor="white"
        )
        self.place_pixel(self.current_hotkey, 90, 366, 313, 37)
        self.current_hotkey.bind("<FocusOut>", lambda e: self.save_current_settings())

        # Відображення збереженої гарячої клавіші
        saved_hotkey = self.settings_data.get("hotkeys", "").strip()
        display_hotkey = saved_hotkey.replace("<", "").replace(">", "").replace("+", " + ")
        self.current_hotkey.insert(0, display_hotkey or " Введіть комбінацію клавіш...")

        # Кнопка зміни гарячої клавіші
        self.change_htk_button = tk.Button(
            self,
            text=" Change Hotkey",
            compound="left",
            font=("Wendy One", 12),
            activebackground="#010101",
            activeforeground="#808080",
            border=2,
            relief="ridge",
            command=self.save_current_settings
        )
        icon_change = self.load_image("icon_change.png", (20, 20))
        if icon_change:
            # noinspection PyTypeChecker
            self.change_htk_button.config(image=icon_change)
            self.change_htk_button.image = icon_change
        self.place_pixel(self.change_htk_button, 90, 443, 313, 37)

    def central(self):
        """Створює центральну частину (логотип)."""
        photo = self.load_image("icon.png", (416, 357))
        if photo:
            self.main_photo_label = tk.Label(
                self,
                image=photo,
                anchor='center',
                borderwidth=0
            )
            self.main_photo_label.image = photo
            self.main_photo_label.place(relx=0.5, rely=0.5, anchor="center")

    def right_side(self):
        """Створює праву панель (налаштування теми, режиму, інструкції)."""
        # Заголовок налаштувань
        self.app_sett_label = tk.Label(
            self,
            text="Application Settings",
            borderwidth=0,
            font=("Cabin", 30)
        )
        self.place_pixel(self.app_sett_label, 1050, 168)

        # Стиль для радіокнопок
        rb_style = {
            "font": ("Wendy One", 10),
            "bg": "#010101",
            "fg": "#808080",
            "activeforeground": "white",
            "selectcolor": "#404040",
            "borderwidth": 0,
            "highlightthickness": 0
        }

        # Рамка вибору теми
        self.radio_frame_theme = tk.Frame(
            self,
            bg="#010101",
            highlightthickness=2,
            highlightbackground="#808080",
            highlightcolor="white"
        )
        self.place_pixel(self.radio_frame_theme, 1050, 248, 313, 40)

        # Підпис "Dark / Light mode"
        self.modes_label = tk.Label(
            self,
            text="Dark / Light mode",
            font=("Wendy One", 12),
            borderwidth=0
        )
        self.place_pixel(self.modes_label, 1055, 256)

        # Радіокнопки теми
        self.rb_dark = tk.Radiobutton(
            self,
            variable=self.themes_var,
            value="Dark",
            command=self.default_theme,
            **rb_style
        )
        self.place_pixel(self.rb_dark, 1300, 256)

        self.rb_light = tk.Radiobutton(
            self,
            variable=self.themes_var,
            value="Light",
            command=self.default_theme,
            **rb_style
        )
        self.place_pixel(self.rb_light, 1330, 256)

        # Вибір режиму роботи
        self.radio_frame_work = tk.Frame(
            self,
            highlightthickness=2,
            highlightbackground="#808080",
            highlightcolor="white"
        )
        self.place_pixel(self.radio_frame_work, 1050, 304, 313, 40)

        # Підпис "Close / Active app"
        self.app_work_label = tk.Label(
            self,
            text="Close / Active app",
            font=("Wendy One", 12),
            borderwidth=0
        )
        self.place_pixel(self.app_work_label, 1055, 313)

        # Радіокнопки режиму
        self.rb_close = tk.Radiobutton(
            self,
            variable=self.app_work_var,
            value="close",
            command=self.close_app,
            **rb_style
        )
        self.place_pixel(self.rb_close, 1300, 313)

        self.rb_open = tk.Radiobutton(
            self,
            variable=self.app_work_var,
            value="open",
            **rb_style
        )
        self.place_pixel(self.rb_open, 1330, 313)

        # Кнопка інструкції
        self.instruction_button = tk.Button(
            self,
            text=" Instruction",
            compound="left",
            font=("Wendy One", 12),
            activebackground="#010101",
            activeforeground="#808080",
            border=1,
            relief="ridge",
            command=self.open_additional_window
        )
        instruction = self.load_image("book.png", (20, 20))
        if instruction:
            # noinspection PyTypeChecker
            self.instruction_button.config(image=instruction)
            self.instruction_button.image = instruction
        self.place_pixel(self.instruction_button, 1050, 366, 210, 37)

        # Кнопка AI чату (смайлик)
        self.help_img = tk.Button(
            self,
            activebackground="#010101",
            borderwidth=0,
            highlightthickness=0,
            command=self.open_chat
        )
        chat_img = self.load_image("smile.png", (40, 45))
        if chat_img:
            # noinspection PyTypeChecker
            self.help_img.config(image=chat_img)
            self.help_img.image = chat_img
        self.place_pixel(self.help_img, 1300, 363)

    def check_start_mode(self):
        """Перевіряє режим при запуску та запускає/зупиняє хоткеї."""
        self.save_current_settings()
        if self.app_work_var.get() == "close":
            self.close_app()
        else:
            if self.hotkey_manager:
                self.hotkey_manager.listening()

    def close_app(self):
        """Призупиняє роботу додатку (режим Close)."""
        self.app_work_var.set("close")

        # Зупинка слухача гарячих клавіш
        if self.hotkey_manager:
            self.hotkey_manager.stop_listener()
            print("Хоткеї зупинено (Close mode).")

        # Згортання головного вікна
        self.withdraw()

        # Відкриття вікна повідомлення
        if self.notification_window and self.notification_window.winfo_exists():
            self.notification_window.deiconify()
            self.notification_window.lift()
        else:
            self.notification_window = self.open_additional_window(
                content="Додаток призупинено.\nКонвертація вимкнена.",
                button_text="▶ ЗАПУСТИТИ",
                button_command=self.open_app
            )
            self.notification_window.protocol("WM_DELETE_WINDOW", self.notification_window.withdraw)

        self.save_current_settings()

    def open_app(self):
        """Відновлює роботу додатку (режим Open)."""
        self.app_work_var.set("open")

        # Закриття вікна повідомлення
        if self.notification_window and self.notification_window.winfo_exists():
            self.notification_window.destroy()
            self.notification_window = None

        # Відновлення головного вікна
        self.deiconify()
        self.lift()

        # Перезапуск слухача гарячих клавіш
        if self.hotkey_manager:
            self.hotkey_manager.stop_listener()
            self.hotkey_manager.listening()

        self.save_current_settings()

    def save_current_settings(self):
        """
        Зберігає поточні налаштування в файл JSON.

        Обробляє:
        - Форматування гарячих клавіш (<ctrl>+<alt>+c)
        - Визначення напрямку конверсії (ENG_TO_UKR або UKR_TO_ENG)
        - Оновлення хоткеїв у реальному часі
        """
        # Отримання та очищення значення гарячої клавіші
        hotkey_value = self.current_hotkey.get() if self.current_hotkey else ""
        if "Введіть ваш текст" in hotkey_value or "Введіть комбінацію клавіш" in hotkey_value:
            hotkey_value = ""

        # Форматування гарячої клавіші
        if hotkey_value:
            clean_value = hotkey_value.lower().replace("<", "").replace(">", "").replace(" ", "")
            parts = clean_value.split('+')
            formatted_parts = []
            special_keys = {
                'ctrl', 'alt', 'shift', 'cmd', 'win', 'tab', 'enter', 'esc', 'space',
                'backspace', 'delete', 'insert', 'home', 'end', 'pageup', 'pagedown',
                'f1', 'f2', 'f3', 'f4', 'f5', 'f6', 'f7', 'f8', 'f9', 'f10', 'f11', 'f12'
            }
            for part in parts:
                if part in special_keys:
                    formatted_parts.append(f"<{part}>")
                else:
                    formatted_parts.append(part)
            hotkey_value = '+'.join(formatted_parts)

        # Визначення напрямку конверсії
        current_source = self.source_btn.get() if self.source_btn else "English"
        direction = "ENG_TO_UKR" if current_source == "English" else "UKR_TO_ENG"

        # Збір налаштувань
        current_settings = {
            "theme": self.themes_var.get(),
            "app_mode": self.app_work_var.get(),
            "target_language": self.target_btn.get() if self.target_btn else "Ukrainian",
            "source_language": current_source,
            "hotkeys": hotkey_value,
            "direction": direction
        }

        # Збереження в файл
        self.settings.save_settings(current_settings)
        print(f"Збережено. Напрямок: {direction}, Хоткей: {hotkey_value}")

        # Оновлення менеджера гарячих клавіш
        if self.hotkey_manager:
            self.hotkey_manager.CONVERSION_DIRECTION = direction
            if hotkey_value:
                self.hotkey_manager.update_hotkey(hotkey_value)


if __name__ == "__main__":
    app = GUI()
    app.mainloop()
