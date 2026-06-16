# 🤖 Smart Business Helper Bot

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Aiogram](https://img.shields.io/badge/Aiogram-3.x-2496ED.svg)
![Architecture](https://img.shields.io/badge/Architecture-FSM-success.svg)

An intelligent Telegram Bot built with `aiogram v3` designed to automate order processing and serve as a lightweight CRM (Customer Relationship Management) system for freelancers and small businesses.

## Features
- **Asynchronous Architecture**: Built on modern `asyncio` for high performance.
- **Finite State Machine (FSM)**: Manages complex conversational flows (e.g., multi-step order creation) flawlessly.
- **Admin Analytics**: Built-in commands to view current sales and order pipelines.

## Technologies Used
- `Python 3.10+`
- `aiogram 3.x`
- *Designed for future integration with SQLAlchemy & PostgreSQL.*

## Setup & Execution

1. Clone the repository:
```bash
git clone https://github.com/layf-dev/smart-crm-bot.git
cd smart-crm-bot
```

2. Install dependencies:
```bash
pip install aiogram
```

3. Insert your Bot Token:
Open `bot.py` and replace `YOUR_TELEGRAM_BOT_TOKEN_HERE` with your token from BotFather.

4. Run the bot:
```bash
python bot.py
```

## Demo Flow
1. User sends `/start`
2. User sends `/new_order` and follows the FSM prompts.
3. Admin sends `/analytics` to view the saved database entries.
