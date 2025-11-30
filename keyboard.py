import logging
import glob
import os
from telegram import InputFile, Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import logging



PRODUCT_FOLDER = "/Users/joshua.echendu/Documents/async_telegram_bot_dev/ada"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📦 Products", callback_data='products')],
        [InlineKeyboardButton("❓ Help", callback_data='help')],
    ]
    await update.message.reply_text(
        "Welcome! Choose an option:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    print(f"Button clicked with data: {query}")
    await query.answer() # acknowledge the button was clicked

    if query.data == 'products':
        # Send each product with its own buttons
        file_list = glob.glob(os.path.join(PRODUCT_FOLDER, '*.jpg'))

        for path in file_list:
            product_name = os.path.basename(path).replace(".jpg","")  # simple product name

            product_keyboard = [
                [
                    InlineKeyboardButton("🛒💚 Add to cart", callback_data=f"add_{product_name}"),
                    InlineKeyboardButton("🛍️➖ Remove", callback_data=f"remove_{product_name}")
                ]
            ]

            await context.bot.send_photo(
                chat_id=query.message.chat.id,
                photo=InputFile(open(path, 'rb')),
                caption=f"Product: {product_name}",
                reply_markup=InlineKeyboardMarkup(product_keyboard)
            )

    elif query.data.startswith("add_"):
        product_name = query.data.replace("add_", "")
        await query.message.reply_text(f"✅ {product_name} added to cart!")

    elif query.data.startswith("remove_"):
        product_name = query.data.replace("remove_", "")
        await query.message.reply_text(f"❌ {product_name} removed from cart!")

    elif query.data == 'help':
        await query.edit_message_text("This is the help section.")
        back_keyboard = [[InlineKeyboardButton("🔙 Back", callback_data='back')]]
        await query.edit_message_reply_markup(InlineKeyboardMarkup(back_keyboard))

    elif query.data == 'back':
        main_keyboard = [
            [InlineKeyboardButton("📦 Products", callback_data='products')],
            [InlineKeyboardButton("❓ Help", callback_data='help')],
        ]
        await query.edit_message_text("Welcome! Choose an option:")
        await query.edit_message_reply_markup(InlineKeyboardMarkup(main_keyboard))

if __name__ == '__main__':
    app = ApplicationBuilder().token("7082864422:AAGqRNfu-sXqT3ypBKQC4wrvND-YfISxTBw").build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))
    logging.info("Bot is starting...")
    app.run_polling()
