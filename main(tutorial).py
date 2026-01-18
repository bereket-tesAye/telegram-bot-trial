import os
import string
import telebot
from telebot.types import ReplyKeyboardMarkup


API_KEY = "8391647936:AAEMgHbsLG0UqbSnpiU7x0Vl2zqmCvAJcm0"
bot = telebot.TeleBot(API_KEY)
reply_keyboard = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
reply_keyboard.add(
    "I want someone to talk to",
    "I want to know more about jesus christ",
    "I want to accept jesus christ as lord and my savior",
    "I want bible study plan",
    "I pressed it by mistake"
)

elelebot = "t.me/bythegraceofthelordbot"  #COUNSELING BOT USERNAME

@bot.message_handler(commands= ['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome to the Bot! please choose an option below", reply_markup=reply_keyboard)

@bot.message_handler(func = lambda message: True)
def check_button(message):
    if message.text == "I want someone to talk to":
        bot.send_message(message.chat.id, f"thank you for reaching out. please connect with our counseling bot {elelebot}")#COUNSELING BOT USERNAME
    elif message.text == "button 2":
        bot.reply_to(message.chat.id, "You pressed Button 2")
    else:
        bot.reply_to(message.chat.id, "I don't understand. Please press a button.")     

@bot.message_handler(commands=['Greet'])
def greet(message):
    bot.reply_to(message.chat.id, "Greeting! How are you?")

@bot.message_handler(commands=['Hello'])
def hello(message):
    bot.send_message(message.chat.id, "Hello! How are you?")


bot.polling()