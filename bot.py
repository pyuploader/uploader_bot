import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")  # We'll set this in Render, so it stays private
TARGET_CHAT_ID = os.getenv("TARGET_CHAT_ID")  # ID of the chat/group where files will be uploaded

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['document', 'video', 'photo'])
def handle_file(message):
    bot.forward_message(TARGET_CHAT_ID, message.chat.id, message.message_id)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Hello! Send me any file, video, or image, and I'll upload it to the target chat.")

bot.polling(none_stop=True)