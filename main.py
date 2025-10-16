from telebot import TeleBot

from config import Config
from my_ai import AI

ai = AI()

config = Config()
bot = TeleBot(config.tg_api)


@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am CompactAI.
I am here to help you!\
""")


@bot.message_handler(func=lambda msg: True)
def talk(message):
    response = ai.get_ai_response(message.text)
    bot.send_message(message.chat.id, response)


bot.infinity_polling()
