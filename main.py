import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "سلام! خوش اومدی 🌸")

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, "دستورها: /start و /help")

bot.infinity_polling()
