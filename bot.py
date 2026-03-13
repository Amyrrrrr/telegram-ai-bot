from transformers import pipeline
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
from config import TELEGRAM_TOKEN

print("Loading AI model...")

generator = pipeline("text-generation", model="distilgpt2")

print("Model loaded!")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я AI бот. Задай мне любой вопрос.")

async def ask_ai(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text
    print("User message:", user_message)

    try:

        response = generator(
         f"Question: {user_message}\nAnswer:",
         max_new_tokens=60,
         temperature=0.7,
         repetition_penalty=1.3
        )
        ai_message = response[0]["generated_text"]

        await update.message.reply_text(ai_message)

    except Exception as e:

        print("Error:", e)
        await update.message.reply_text("Ошибка генерации ответа.")

app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ask_ai))

print("AI Bot started")

app.run_polling()