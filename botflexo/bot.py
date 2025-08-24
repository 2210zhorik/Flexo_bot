from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

TOKEN = "ТОКЕН_ОТ_BOTFATHER"

def start(update, context):
    update.message.reply_text("Привет! Я проверяю макеты для печати. Пришли файл (PDF/AI/CDR).")

def handle_file(update, context):
    file = update.message.document.get_file()
    filepath = f"/tmp/{update.message.document.file_name}"
    file.download(filepath)
    update.message.reply_text(f"Файл {update.message.document.file_name} получен! (проверка пока тестовая)")

updater = Updater(TOKEN, use_context=True)
dp = updater.dispatcher
dp.add_handler(CommandHandler("start", start))
dp.add_handler(MessageHandler(Filters.document, handle_file))

updater.start_polling()
updater.idle()