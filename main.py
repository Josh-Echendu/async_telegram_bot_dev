from telegram import Update, KeyboardButton, ReplyKeyboardMarkup, ChatPermissions  # Update → Represents an incoming update from Telegram, like a message or command.
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackContext # ContextTypes → Provides the context for the message or chat, like info about who sent it, what chat it came from, etc.
from telegram.ext import MessageHandler, filters
from telegram.ext import ChatMemberHandler
import logging
from telegram import ReplyKeyboardRemove
from telegram import ChatMember

import zipfile
from telegram import InputFile
import shutil
import glob
from telegram import Update
from telegram.ext import ContextTypes
import os
from telegram import InputFile, Update, InlineKeyboardButton, InlineKeyboardMarkup



async def logger(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
        Logs incoming updates and context for debugging purposes.
    """
    logging.info("Received /start command: %s", context)
    logging.info("Bot details: %s", context.bot)
    logging.info("arguments: %s", context.args)
    logging.info("user_data: %s", context.chat_data)
    logging.info("Update details: %s", update)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)



# Update → Represents an incoming update from Telegram, like a message or command.
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    
    # This sends a message back to the user who typed /start. The chat_id parameter tells the bot where to send the message. In Telegram, every chat has a unique ID: A private chat with a user has an ID. A group or channel has an ID.
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Hello! I'm Josh's bot.")

    keyboard = [
        ["📦 Products", "🛒 Cart"],
        ["💳 Payments", "📜 Orders"],
        ["🔙 Back", "❓ Help"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True, # Makes the buttons smaller so they fit neatly on the user's screen
        one_time_keyboard=False # Keeps the keyboard visible after the user taps a button.
    )

    await update.message.reply_text(
        "Welcome! Choose an option:",
        reply_markup=reply_markup
    )


async def dynamic_inline(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    
    options = ["Option A", "Option B", "Option C"]
    keyboard = [ [opt] for opt in options ]  # Each option on its own row
    reply_markup = ReplyKeyboardMarkup(
        keyboard, resize_keyboard=True, one_time_keyboard=True
    )
    await update.message.reply_text("Pick one option:", reply_markup=reply_markup)


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    await update.message.reply_text("Welcome to Josh's help message.")

async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)

    # new_chat_members → List of new members that were added to the chat.
    new_member = update.message.new_chat_members
    for member in new_member:
        await update.message.reply_text(f"Welcome to the group, {member.full_name}!")   
    print("New members:", new_member)


async def send_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    photo_url = r"/Users/joshua.echendu/Documents/async_telegram_bot/leganes.jpeg"  # Replace with your photo URL
    await context.bot.send_photo(chat_id=update.effective_chat.id, photo=photo_url, caption="Here is your photo!")


async def send_zip_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    zip_path = r"/Users/joshua.echendu/Documents/async_telegram_bot/ada"  # Replace with your ZIP file path

    # zip the folder
    zip_path = shutil.make_archive("adachi", "zip", zip_path)

    # Send ZIP file using InputFile(for sending large files) same works for documents files and audio files
    document_file = InputFile(open(zip_path, "rb"))
    await context.bot.send_document(
        chat_id=update.effective_chat.id,
        document=document_file,
        caption="Here is your zip file!"
    )


async def receive_send_zip_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    
    file = update.message.document
    print("file:", file)

    if file.mime_type != 'application/zip' and not file.file_name.endswith('.zip'):
        await update.message.reply_text("Please send a valid ZIP file.")
        return

    # Download ZIP
    telegram_file = await file.get_file()
    save_path = f"/Users/joshua.echendu/Documents/async_telegram_bot/journals/{file.file_name}"
    await telegram_file.download_to_drive(save_path)

    await update.message.reply_text(f"ZIP received and saved as: {file.file_name}")

    # for sending large files
    document_file = InputFile(open(save_path, "rb"))

    # ✅ Send ZIP file back to the user
    await context.bot.send_document(
        chat_id=update.effective_chat.id,
        document=document_file,
        caption="Here is your zip file!"
    )

    # # Alternative way to send file(small files )
    # await context.bot.send_document(
    #     chat_id=update.effective_chat.id,
    #     document=open(save_path, "rb"),
    #     caption="Here is your zip file!"
    # )

async def audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    audio_path = r"/Users/joshua.echendu/Documents/async_telegram_bot/Adelitas_Way_Cage_The_Beast_Lyrics_.mp3"  # Replace with your audio file path
    
    # Send audio file using InputFile(for sending large audio files) same works for documents files and audio files
    audio_file = InputFile(open(audio_path, "rb"))
    await context.bot.send_audio(
        chat_id=update.effective_chat.id,
        audio=audio_file,
        caption="Here is your audio file!"
    )

async def receive_send_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    file = update.message.audio
    print("file:", file)
    
    if file.mime_type != 'audio/mpeg' and not file.file_name.endswith('.mp3'):
        await update.message.reply_text("Please send a valid MP3 audio file.")
        return

    telegram_file = await file.get_file()

    save_path = f"/Users/joshua.echendu/Documents/async_telegram_bot/audios/{file.file_name}"
    await telegram_file.download_to_drive(save_path)
    await update.message.reply_text(f"Audio file received and saved as: {file.file_name}")

    audio_file = InputFile(open(save_path, "rb"))

    # Send audio file back to the user
    await context.bot.send_audio(
        chat_id=update.effective_chat.id,
        audio=audio_file,
        caption="Here is your audio file!"
    )

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)
    words = update.message.text.lower().split()
    blacklists = ['fuck', 'hate', 'fight', 'negro', 'black', 'fool']

    if any(word in blacklists for word in words):
        await update.message.reply_text("This message contains inappropriate content and will be deleted.")
        await update.message.delete()
        return 

    
    text = update.message.text
    if text == "📦 Products":
        ada_folder = "/Users/joshua.echendu/Documents/async_telegram_bot_dev/ada"
        await update.message.reply_text("Here are our products...")
        
        file_list = glob.glob(os.path.join(ada_folder, '*.jpg'))
        for path in file_list:
            product_name = os.path.basename(path).replace(".jpg","")  # simple product name

            product_keyboard = [
                [
                    InlineKeyboardButton("🛒💚 Add to cart", callback_data=f"add_{product_name}"),
                    InlineKeyboardButton("🛍️➖ Remove", callback_data=f"remove_{product_name}")
                ]
            ]

            input_file = InputFile(open(path, 'rb'))
            await context.bot.send_photo(
                chat_id=update.effective_chat.id, 
                photo=input_file,
                caption=f"Product: {product_name}",
                reply_markup=InlineKeyboardMarkup(product_keyboard)
            )


    if text == "❓ Help":

        # Reuse the /help command function
        await help(update, context) # Just call your help function directly

        return

    if text == "🔙 Back":
        # Reuse the /help command function
        await remove_keyboard(update, context) # Just call your help function directly
        return 


async def ban_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)

    # update.message = "your '/ban' message" The message that triggered the bot, .reply_to_message = "the “hello” message you replied to", .from_user = "the person who said “hello”", .id = "that person's Telegram ID"
    user_id = update.message.reply_to_message.from_user.id # Get the ID of the person I replied to. This is the person we want to ban.
    
    # chat_id = the current group, user_id = the person you replied to
    await context.bot.ban_chat_member(chat_id=update.effective_chat.id, user_id=user_id)
    await update.message.reply_text("User has been banned.")


async def mute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await logger(update, context)

    user_id = update.message.reply_to_message.from_user.id # Get the ID of the person I replied to. This is the person we want to mute.

    # Create ChatPermissions object with can_send_messages set to False
    permissions = ChatPermissions(can_send_messages=False)

    # Restrict the user from sending messages
    await context.bot.restrict_chat_member(
        chat_id=update.effective_chat.id,
        user_id=user_id,
        permissions=permissions
    )
    await update.message.reply_text("User has been muted.")


async def cancel_keyboard(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["Cancel", "OK"]]
    reply_markup = ReplyKeyboardMarkup(
        keyboard, resize_keyboard=True, one_time_keyboard=True
    )

    await update.message.reply_text(
        "Enter your full name:", reply_markup=reply_markup
    )

async def shop(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # chat_id = update.effective_chat.id → get the current chat ID.
    chat_id = update.effective_chat.id

    # user_id = update.effective_user.id → get the ID of the person sending the command.
    user_id = update.effective_user.id

    # member = await context.bot.get_chat_member(...) → fetches the user’s info in this chat.
    member = await context.bot.get_chat_member(
        chat_id=chat_id,
        user_id=user_id,
    )
    print("member: 🧒🧒🧒🧒", member)

    user_is_admin = member.status in ["administrator", "creator"]

    if user_is_admin:
        keyboard = [["📊 Stats"], ["🚫 Ban User"], ["🔙 Back"]]
    else:
        keyboard = [["🛒 Shop"], ["📜 Orders"], ["🔙 Back"]]

    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text("Choose an option:", reply_markup=reply_markup)


async def remove_keyboard(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Removed keyboard.",
        reply_markup=ReplyKeyboardRemove()
    )


if __name__ == '__main__':
    logging.info("Bot is starting...") 

    # ApplicationBuilder → Used to create your bot app. Think of it as starting a new bot instance.
    app = ApplicationBuilder().token("7082864422:AAGqRNfu-sXqT3ypBKQC4wrvND-YfISxTBw").build() # .build() → Finalizes and creates the bot instance.

    # CommandHandler → Lets your bot listen for commands like /start, /help, etc.
    start_handler = CommandHandler(command='start', callback=start) # This tells the bot: “Whenever someone types /start, run the start function.”
    help_handler = CommandHandler(command='help', callback=help)

    # “If someone joins the group, run the "welcome" function.”
    welcome_handler = MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome) # “Only trigger this handler when the message is a new chat member joined event.”
    
    # In Telegram, commands are messages that start with '/', like /start, /help, /echo. ~filters.COMMAND → Exclude commands (like /start or /help) from triggering this handler.
    # echo_handler = MessageHandler(filters.TEXT & ~filters.COMMAND, echo) # filters.TEXT → Only handle text messages.

    photo_handler = CommandHandler(command='photo', callback=send_photo)

    # send zip file
    zip_handler = CommandHandler(command='document', callback=send_zip_file)

    # Receive ZIP files
    receive_zip_handler = MessageHandler(filters.Document.ZIP, receive_send_zip_file)

    # send audio file
    audio_handler = CommandHandler(command='audio', callback=audio)

    # Receive audio files
    receive_audio_handler = MessageHandler(filters.AUDIO, receive_send_audio)

    # delete message handler
    delete_handler = MessageHandler(filters.TEXT & ~filters.COMMAND, echo)

    ban_member_handler = CommandHandler(command='ban', callback=ban_member)
    mute_handler = CommandHandler(command='mute', callback=mute)
    dynamic_handler = CommandHandler(command='dynamic', callback=dynamic_inline)
    cancel_handler = CommandHandler(command='cancel', callback=cancel_keyboard)
    shop_handler = CommandHandler(command='shop', callback=shop)

    # Adds the photo_handler to the bot so it actually listens for /photo.
    app.add_handler(photo_handler)
    # Adds the start_handler to the bot so it actually listens for /start.
    app.add_handler(start_handler)
    app.add_handler(help_handler)
    app.add_handler(welcome_handler)
    app.add_handler(zip_handler)
    app.add_handler(audio_handler)
    app.add_handler(receive_zip_handler)

    # Adds the receive_audio_handler to the bot so it actually listens for audio messages.
    app.add_handler(receive_audio_handler)
    app.add_handler(delete_handler)  # group=0 → Ensures this handler runs before others in the same group.
    app.add_handler(ban_member_handler)
    app.add_handler(mute_handler)
    app.add_handler(CommandHandler("remove", remove_keyboard))
    app.add_handler(dynamic_handler)
    app.add_handler(cancel_handler)
    app.add_handler(shop_handler)
    app.add_handler(CallbackQueryHandler(button_click))



    # “Polling” → The bot checks Telegram constantly for new messages or commands.
    app.run_polling()