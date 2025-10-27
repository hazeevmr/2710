import requests
from telegram import Update
from telegram.ext import Updater, MessageHandler, Filters, CallbackContext

# Токен твоего бота
TELEGRAM_TOKEN = '8295816190:AAH_CSC-2G7p2O02ct58EkZo7t8p7XVYVLM'
QWEN_API_URL = 'https://your-qwen-api-endpoint.com/v1/chat/completions'
QWEN_API_KEY = 'твой_ключ_доступа'

def handle_message(update: Update, context: CallbackContext):
    user_message = update.message.text

    # Отправка запроса к Qwen
    headers = {
        'Authorization': f'Bearer {QWEN_API_KEY}',
        'Content-Type': 'application/json'
    }
    data = {
        "model": "qwen-max",
        "messages": [{"role": "user", "content": user_message}]
    }

    response = requests.post(QWEN_API_URL, json=data, headers=headers)
    bot_reply = response.json().get("choices")[0]["message"]["content"]

    # Ответ в Telegram
    update.message.reply_text(bot_reply)

def main():
    updater = Updater(TELEGRAM_TOKEN)
    dp = updater.dispatcher
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
