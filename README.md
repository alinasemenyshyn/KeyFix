# KeyFix ⌨️

> Кросплатформний десктопний застосунок для миттєвої конвертації тексту між розкладками клавіатури

---

## Про проєкт

Набрали текст не тією мовою? **KeyFix** конвертує виділений текст між розкладками клавіатури за одне натискання гарячих клавіш - без повторного введення, у будь-якому застосунку.

```
"ghbdtn" → "привіт"   (ENG → UKR)
"привіт" → "ghbdtn"   (UKR → ENG)
```

---

## Як це працює

1. Виділіть текст у будь-якому застосунку
2. Натисніть `Ctrl+Alt+C` (або власну комбінацію)
3. KeyFix копіює текст → конвертує → вставляє на місце

Буфер обміну після операції відновлюється до попереднього вмісту.

---

## Можливості

- **Конвертація гарячою клавішею** - працює у будь-якому вікні
- **Два напрямки** - ENG → UKR та UKR → ENG, перемикається у GUI
- **Власні гарячі клавіші** - задайте будь-яку комбінацію у налаштуваннях
- **Темна / світла тема** - перемикайте одним кліком
- **Системний трей** - працює у фоні, не займає місця
- **AI-асистент** - вбудований чат-бот (Groq API + Llama 3.3 70B)
- **Автооновлення** - перевірка нових версій через GitHub Gist
- **Єдиний екземпляр** - захист від подвійного запуску

---

## Структура проєкту

```
KeyFix/
├── main.py                  # Об'єднання модулів, трей, автооновлення
├── settings.py              # Клас Settings - збереження конфігу по ОС
├── src/
│   ├── gui.py               # Головне вікно (Tkinter)
│   ├── converter.py         # Ядро конвертації тексту
│   ├── hotkey_manager.py    # Перехоплення гарячих клавіш
│   ├── ai_chat_bot.py       # AI-асистент (Groq API)
│   ├── bot_gui.py           # GUI чат-бота
│   └── __init__.py
├── data/
│   ├── map_ukr_eng.json     # Таблиця відповідності символів
│   ├── settings.json        # Поточні налаштування користувача
│   └── img/                 # Іконки та зображення
├── .env                     # GROQ_API_KEY (не комітити!)
├── .gitignore
├── requirements.txt
└── LICENSE
```

---

## Встановлення

### 1. Системні залежності

| ОС | Що потрібно | Команда |
|---|---|---|
| Windows | — | — |
| macOS | — | — |
| Linux (Debian/Ubuntu) | `xclip` | `sudo apt-get install xclip` |
| Linux (Fedora/RHEL) | `xclip` | `sudo dnf install xclip` |

### 2. Клонування та середовище

```bash
git clone https://github.com/alinasemenyshyn/KeyFix.git
cd KeyFix

python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Залежності

```bash
pip install -r requirements.txt
```

Основні бібліотеки:

```
groq
keyboard
pynput
pyperclip
Pillow
pystray
requests
tendo
```

### 4. API ключ для AI-асистента

Створіть файл `.env` у корені проєкту:

```env
GROQ_API_KEY=your_api_key_here
```

Отримати безкоштовний ключ: [console.groq.com](https://console.groq.com)

### 5. Запуск

```bash
python main.py
```

---

## Налаштування

Конфіг зберігається автоматично залежно від ОС:

| ОС | Шлях |
|---|---|
| Windows | `%APPDATA%\KeyFix\settings.json` |
| macOS | `~/Library/Application Support/KeyFix/settings.json` |
| Linux | `~/.config/KeyFix/settings.json` |

Приклад `settings.json`:

```json
{
    "theme": "Dark",
    "app_mode": "open",
    "source_language": "Ukrainian",
    "target_language": "English",
    "hotkeys": "<ctrl>+<alt>+i",
    "direction": "UKR_TO_ENG"
}
```

---

## AI-асистент

Вбудований чат-бот на базі **Groq API** + **Llama 3.3 70B** відповідає на питання щодо налаштування та використання KeyFix.

Відкрити: кнопка 😊 у правій частині головного вікна.

> Ліміт безкоштовного тарифу Groq: ~15 запитів/хвилину.

---

## Завантажити програму можна за посиланням https://drive.google.com/drive/folders/1FGsohHgrbRiS3ZBfCwRg1r53Fs6xpCsH?usp=drive_link - Краще обирати останню версію!)
