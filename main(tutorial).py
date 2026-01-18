import os
import telebot
from telebot.types import ReplyKeyboardMarkup


API_KEY = "8391647936:AAEMgHbsLG0UqbSnpiU7x0Vl2zqmCvAJcm0"
bot = telebot.TeleBot(API_KEY)
reply_keyboad = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
reply_keyboad.add("I want someone to talk to", "I want to know more about jesus christ", "I want to accept jesus christ as lord and my savior", "I want bible study plan", "I pressed it by mistake")

@bot.message_handler(commands= ['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome to the Bot!", reply_markup=reply_keyboad)

@bot.message_handler(func = lambda message: True)
def check_button(message):
    if message.text == "button 1":
        bot.reply_to(message, "You pressed Button 1")
    elif message.text == "button 2":
        bot.reply_to(message, "You pressed Button 2")
    else:
        bot.reply_to(message, "I don't understand. Please press a button.")     

@bot.message_handler(commands=['Greet'])
def greet(message):
    bot.reply_to(message, "Greeting! How are you?")

@bot.message_handler(commands=['Hello'])
def hello(message):
    bot.send_message(message.chat.id, "Hello! How are you?")


bot.polling()