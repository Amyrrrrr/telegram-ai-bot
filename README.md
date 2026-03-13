# AI Telegram Bot

This project is a simple Telegram bot written in Python that can generate text answers using a small AI language model.

The bot uses the HuggingFace Transformers library with the DistilGPT2 model to generate responses to user questions.

## Features

- Telegram bot built with python-telegram-bot
- AI text generation using transformers
- Simple question-answer interaction
- Easy to run locally

## Technologies Used

- Python
- python-telegram-bot
- HuggingFace Transformers
- PyTorch

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/telegram-ai-bot.git

Go to the project folder:

cd telegram-ai-bot

Install dependencies:

pip install -r requirements.txt

## Configuration

Create a file called `config.py` and add your Telegram bot token:

TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

## Run the bot

Start the bot with:

python bot.py

Then open your Telegram bot and start chatting.

## Example

User:
What is Python?

Bot:
Python is a programming language used for many tasks such as web development, data science and automation.