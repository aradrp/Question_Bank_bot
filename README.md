# 🤖 University Entrance Exam Question Bank Bot

A Telegram bot that provides quick and easy access to a bank of university entrance exam questions. It is designed for students preparing for entrance exams, allowing them to practice directly through Telegram without installing an additional application or visiting a separate website.

## ✨ Features

- 📚 Access to categorized question banks organized by subject and topic
- 🎯 Practice mode for university entrance exam preparation
- 🔀 Random question selection
- 💬 Simple, chat-based interface entirely within Telegram
- ⚡ Lightweight, fast, and requires no additional application installation

## 🚀 Quick Start

### Prerequisites

- Python 3
- A Telegram bot token (obtain one from [@BotFather](https://t.me/BotFather))

### Installation

```bash
git clone https://github.com/USERNAME/REPO_NAME.git
cd REPO_NAME
pip install -r requirements.txt
```

### Configuration

Add your bot token to a `.env` file:

```env
BOT_TOKEN=your_telegram_bot_token_here
```

### Run the Bot

```bash
python bot.py
```

## 📖 How to Use

1. Find the bot on Telegram: [@YourBotUsername](https://t.me/YourBotUsername)
2. Send the `/start` command.
3. Select your desired subject or topic.
4. Start practicing questions!

## 🗂 Project Structure

```text
├── bot.py                # Main bot entry point
├── questions/            # Question bank organized by subject
├── handlers/             # Command and message handlers
├── requirements.txt      # Project dependencies
└── README.md
```

## 🤝 Contributing

Contributions are welcome! To contribute to this project:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/my-feature`).
3. Commit your changes.
4. Submit a Pull Request.
