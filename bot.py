# bot.py
import os
import tempfile
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from embedder import embed_and_store
from pdf_processor import extract_text, chunk_text
from chat import chat, conversation_history

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! I am your PDF assistant.\n\n"
        "Send me a PDF file and I will read it.\n"
        "Then ask me any question about it."
    )

async def handle_pdf(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Received your PDF, processing...")

    file = await update.message.document.get_file()
    
    with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
        await file.download_to_drive(tmp.name)
        tmp_path = tmp.name

    text = extract_text(tmp_path)
    chunks = chunk_text(text)
    embed_and_store(chunks, source=tmp_path)
    conversation_history.clear()

    os.unlink(tmp_path)
    await update.message.reply_text("PDF processed. You can now ask me questions about it.")

async def handle_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = update.message.text
    await update.message.reply_text("Thinking...")
    answer = chat(question)
    await update.message.reply_text(answer)

async def handle_unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Please send me a PDF file or ask a question.")

if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Document.PDF, handle_pdf))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_question))
    app.add_handler(MessageHandler(filters.ALL, handle_unknown))
    print("Bot is running...")
    app.run_polling()