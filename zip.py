# import zipfile
# import os

# async def send_zip_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     file = update.message.document

#     # Validate ZIP
#     if file.mime_type != 'application/zip' and not file.file_name.endswith('.zip'):
#         await update.message.reply_text("Please send a valid ZIP file.")
#         return

#     # ✅ Download ZIP
#     telegram_file = await file.get_file()
#     await telegram_file.download_to_drive(zip_path)

#     # Get file path ready
#     zip_path = f"/Users/joshua.echendu/Documents/async_telegram_bot/journals/{file.file_name}"
    
#     # replace .zip with empty string (" ") to create extraction directory
#     extract_dir = zip_path.replace(".zip", "")

#     # ✅ Unzip automatically
#     os.makedirs(extract_dir, exist_ok=True)
#     with zipfile.ZipFile(zip_path, 'r') as zip_ref:
#         zip_ref.extractall(extract_dir)

#     await update.message.reply_text(f"ZIP saved and extracted to:\n{extract_dir}")
