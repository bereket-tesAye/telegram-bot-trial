import os
import telebot
from telebot.types import ReplyKeyboardMarkup

# FIX 1: Either hardcode token OR set environment variable
# Option A: Hardcode (temporarily)

# Option B: Use environment variable (if set)
API_KEY = os.getenv("TELEGRAM_BOT_TOKEN")

bot = telebot.TeleBot(API_KEY)

# FIX 2: MENTOR_CHAT_ID should be integer, not string
MENTOR_CHAT_ID = 5400503163  # Remove quotes

waiting_for_mentor_username = {}

# create reply keyboard
reply_keyboard = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)

# add the buttons
reply_keyboard.add(
    "I want someone to talk to",
    "I want to know more about jesus christ",
    "I want to accept jesus christ as lord and my savior",
    "I want bible study plan",
    "I pressed it by mistake"
)

# counseling bot replacement
counseling_bot = "t.me/AASTU_Anony_Counseling_bot" 

# Set up bot commands menu in Telegram
bot.set_my_commands([
    telebot.types.BotCommand('start', 'Start the bot'),
    telebot.types.BotCommand('help', 'Learn what this bot can do'),
    telebot.types.BotCommand('chat_history', 'View chat history'),
    telebot.types.BotCommand('yes', 'I would like a mentor\'s guidance '),
    telebot.types.BotCommand('no', 'I do not need a mentor\'s guidance'),
])

# Welcome page on the bot
@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = """🙏 Welcome to AASTU Evang Mobilizers Team Bot!

What can this bot do?

📋 Commands:
/start - Show this welcome message
/help - Learn what this bot can do

👇 Or choose an option below:"""
    
    # this will reply keyboard menu
    bot.reply_to(message, welcome_text, reply_markup=reply_keyboard)

@bot.message_handler(commands=['yes'])
def start_mentor_request(message):
    bot.send_message(message.chat.id, """Thank you for your interest in receiving mentorship!
Please enter your telegram username🙏""")
    
    # Mark this user as waiting for username
    waiting_for_mentor_username[message.chat.id] = True

@bot.message_handler(func=lambda message: message.chat.id in waiting_for_mentor_username)
def assign_mentor(message):
    username = message.text.strip()  # get username from user input

    # validate username by adding @
    if not username.startswith('@'):
        username = '@' + username

    # basic validation for username length and spaces
    if len(username) < 4 or ' ' in username:
        bot.send_message(message.chat.id, "❌ Please enter a valid Telegram username (without spaces, at least 3 characters).\n\nExample: @username or just username")
        return

    try:
        # FIX 3: Correct indentation in the f-string
        mentor_message = f"""📩 NEW CONNECTION REQUEST

👤 Username: {username}
🆔 User ID: {message.chat.id}
⏰ Time: {message.date}

📝 Please contact them!"""
        
        # FIX 4: Send to mentor (you)
        bot.send_message(MENTOR_CHAT_ID, mentor_message)
        
        # Confirm to user
        bot.send_message(message.chat.id, f"✅ Great! A mentor will reach out to you soon at {username}. God bless! 🙏")
        
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Error: {str(e)}")
    
    # Remove from waiting list
    if message.chat.id in waiting_for_mentor_username:
        del waiting_for_mentor_username[message.chat.id]
        
# no mentor needed function
@bot.message_handler(commands=['no'])
def no_mentor(message):
    bot.send_message(message.chat.id, "No problem! Feel free to explore the resources here at your own pace. If you ever need guidance, we're here for you. God bless! 🙏")

# help/about command    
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
    
    # reply with help text
    bot.send_message(message.chat.id, help_text)
    
# chat history placeholder
@bot.message_handler(commands=['chat_history'])
def chat_history(message):
    # chat history variable
    chat_history_text = "Your chat history feature is under development. It will be available soon! In the meantime, you can start a new conversation."
    bot.send_message(message.chat.id, chat_history_text)

# buttons to handle different user choices
@bot.message_handler(func=lambda message: True)
def check_button(message):
    # FIX 5: Remove the incorrect if/elif inside "accept jesus" handler
    if message.text == "I want someone to talk to":
        bot.send_message(message.chat.id, f"Thank you for reaching out. Please connect with our counseling bot: {counseling_bot}.")

    elif message.text == "I want to know more about jesus christ":
        response = """Who is Jesus? Understanding the Path to Peace
1. The Universal Reality

Regardless of our background, wealth, or status, every human being faces the same ultimate question: What happens after we die? The Bible promises a place of eternal peace called Heaven, but it also explains why we are currently separated from it.

2. The Problem: Sin and Separation
God created us for fellowship, but we chose our own path. This "sin" isn't just doing bad things; it is a heart of independence from God. Because God is perfectly Holy, He cannot allow sin into His presence. Romans 6:23 warns us that "the wages of sin is death." On our own, we are lost.

3. The Solution: The Sacrifice of Jesus
Since we could not reach up to God, God reached down to us. Jesus Christ, being fully God and fully man, lived the perfect life we couldn't live. He then took our place on the cross.
His Suffering: He took our shame and pain.
His Death: He paid our "legal debt" to God's justice.
His Resurrection: He rose from the dead, proving He has the power to give us new life.

4. How Should We Respond?
Knowing about Jesus is not the same as knowing Him. To have a relationship with Him and the assurance of Heaven, the Bible suggests three steps:
Repent: Turn away from living for yourself and turn toward God.
Believe: Trust that Jesus’ death was for you personally.
Receive: Accept the free gift of salvation. It isn't earned by good works; it is received by faith.

A Simple Prayer to Start:
"Lord Jesus, I know that I am a sinner and I need Your forgiveness. I believe You died for my sins and rose from the dead. I turn from my sins and invite You into my heart to be my Lord and Savior. Amen."
"""
        bot.send_message(message.chat.id, response)
    
    elif message.text == "I want to accept jesus christ as lord and my savior":
        response = """How to Accept Jesus as Your Lord and Savior:

1. Admit you are a sinner (Romans 3:23)
2. Believe Jesus died for your sins (John 3:16)
3. Confess Jesus as Lord (Romans 10:9-10)
4. Pray to accept Him

Sample Prayer:
    "Lord Jesus, I know that I am a sinner and I need Your forgiveness. I believe You died for my sins and rose from the dead. I turn from my sins and invite You into my heart to be my Lord and Savior. Amen."

Would you like to pray this prayer now?
If you have prayed this prayer, welcome to the family of God!
    
would you like some guidance on what to do next?
/yes - I would like a mentor's guidance
/no - I do not need a mentor's guidance
"""
        bot.send_message(message.chat.id, response)
        # FIX 6: Remove these lines - they don't work here
        # if message.text == "yes":
        #     assign_mentor(message)
        # elif message.text == "no":
        #     no_mentor(message)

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
    
    elif message.text == "I pressed it by mistake":
        bot.send_message(message.chat.id, "No problem! 😊 You can always press /start to see the options again or choose what you really need.", reply_markup=reply_keyboard)
    
    else:
        bot.send_message(message.chat.id, "I don't understand. Please press one of the buttons below or use /start to see options.", reply_markup=reply_keyboard)

# start the bot
bot.polling()