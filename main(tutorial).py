import os
import string
import telebot
from telebot.types import ReplyKeyboardMarkup

#api key token
API_KEY = "8391647936:AAEMgHbsLG0UqbSnpiU7x0Vl2zqmCvAJcm0"
bot = telebot.TeleBot(API_KEY)

#create reply keyboard
reply_keyboard = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)

#add the buttons
reply_keyboard.add(
    "I want someone to talk to",
    "I want to know more about jesus christ",
    "I want to accept jesus christ as lord and my savior",
    "I want bible study plan",
    "I pressed it by mistake"
)

#counseling bot replacement
counseling_bot = "t.me/AASTU_Anony_Counseling_bot" 

# Set up bot commands menu in Telegram
bot.set_my_commands([
    telebot.types.BotCommand('start', 'Start the bot'),
    telebot.types.BotCommand('help', 'Learn what this bot can do'),
    telebot.types.BotCommand('chat_history', 'View chat history'),
])

#Welcome page on the bot
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = """🙏 Welcome to AASTU Evang Mobilizers Team Bot!

What can this bot do?

📋 Commands:
/start - Show this welcome message
/help - Learn what this bot can do

👇 Or choose an option below:"""
    
    #this will reply keyboard menu
    bot.reply_to(message, welcome_text, reply_markup=reply_keyboard)

#help function
@bot.message_handler(commands=['help', 'about'])
def show_help(message):
    help_text = """🤖 What can this bot do?

🤗 This bot will help you know Jesus more

📋 Available Commands:
/start - Show welcome message with buttons
/help - Show this help message  
/chat_history - View your chat history

👇 Button Options (press /start to see them):
• "I want someone to talk to" - Connect with counseling for anonymous support
• "I want to know more about jesus christ" - Learn about Jesus, His teachings, and what He did for us
• "I want to accept jesus christ as lord and my savior" - Accept Jesus through guided prayer
• "I want bible study plan" - Get Bible study resources with different study plans  
• "I pressed it by mistake" - Cancel and return to main menu

💡 How to use: 
1. Type /start to see the buttons
2. Click any button for instant help
3. Or type commands directly

❤️ Jesus Loves All"""
    #reply with help text
    bot.send_message(message.chat.id, help_text)
    
#chat history placeholder
@bot.message_handler(commands=['chat_history'])
def chat_history(message):
    #chat history variable
    chat_history_text = "Your chat history feature is under development." \
                        "It will be available soon! In the meantime, " \
                        "you can start a new conversation."
    bot.send_message(message.chat.id, chat_history_text)

#buttons to handle different user choices
@bot.message_handler(func=lambda message: True)

#handle each button press
def check_button(message):
    #1.connect to counseling
    if message.text == "I want someone to talk to":
        bot.send_message(message.chat.id, f"Thank you for reaching out. Please connect with our counseling bot: {counseling_bot}.")

    #2.learn about jesus christ
    elif message.text == "I want to know more about jesus christ":
        response = """Who is Jesus Christ?

Jesus Christ is the Son of God who came to earth to save humanity from sin. Key beliefs about Jesus:

• He is fully God and fully man
• He lived a sinless life
• He died on the cross for our sins
• He rose from the dead on the third day
• He offers eternal life to all who believe in Him

"For God so loved the world that he gave his one and only Son, that whoever believes in him shall not perish but have eternal life." - John 3:16

Would you like to know more about His teachings?"""
        bot.send_message(message.chat.id, response)
    
    #3.accept jesus christ
    elif message.text == "I want to accept jesus christ as lord and my savior":
        response = """How to Accept Jesus as Your Lord and Savior:

1. Admit you are a sinner (Romans 3:23)
2. Believe Jesus died for your sins (John 3:16)
3. Confess Jesus as Lord (Romans 10:9-10)
4. Pray to accept Him

Sample Prayer:
"Dear Jesus, I believe you are the Son of God. I confess my sins and ask for your forgiveness. I accept you as my Lord and Savior. Thank you for dying for me and giving me eternal life. Amen."

Would you like to pray this prayer now?"""
        bot.send_message(message.chat.id, response)
    
    #4.bible study plan
    elif message.text == "I want bible study plan":
        response = """Bible Study Plan Suggestions:

📖 For Beginners:
1. Start with the Gospel of John
2. Read Psalms for encouragement
3. Study the Book of Romans

📖 30-Day Plan:
• Days 1-7: Gospel of Mark
• Days 8-15: Psalms 1-30
• Days 16-23: Book of Acts
• Days 24-30: Philippians & James

📖 Topics to Study:
• Love (1 Corinthians 13)
• Faith (Hebrews 11)
• Prayer (Matthew 6:5-15)
• Salvation (Ephesians 2:8-9)

Would you like a specific plan or have questions?"""
        bot.send_message(message.chat.id, response)
    
    #5.mistake button
    elif message.text == "I pressed it by mistake":
        bot.send_message(message.chat.id, "No problem! 😊 You can always press /start to see the options again or choose what you really need.", reply_markup=reply_keyboard)
    
    else:
        bot.send_message(message.chat.id, "I don't understand. Please press one of the buttons below or use /start to see options.", reply_markup=reply_keyboard)

# @bot.message_handler(commands=['Greet'])
# def greet(message):
#     bot.send_message(message.chat.id, "Greetings! How are you today? I'm here to help you on your spiritual journey.")

# @bot.message_handler(commands=['Hello'])
# def hello(message):
#     bot.send_message(message.chat.id, "Hello! How can I assist you today? You can use /help to see what I can do.")

bot.polling()