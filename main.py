import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get token from environment
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    logger.error("TELEGRAM_BOT_TOKEN not found in environment!")
    raise ValueError("TELEGRAM_BOT_TOKEN environment variable not set.")

# Command handlers
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a welcome message when /start is issued."""
    await update.message.reply_text(
        "🤖 Welcome to ForexBot!\n\n"
        "I'm your Forex analysis assistant.\n\n"
        "📊 Available Commands:\n"
        "/start - Welcome message\n"
        "/help - Show this help menu\n"
        "/news - Get latest Forex news\n"
        "/analyze - Analyze currency pairs\n\n"
        "🔧 More features coming soon!"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a help message when /help is issued."""
    await update.message.reply_text(
        "📊 Available Commands:\n\n"
        "/start - Welcome message\n"
        "/help - Show this help menu\n"
        "/news - Latest Forex news\n"
        "/analyze - Analyze currency pairs\n\n"
        "💡 Just send me any message and I'll respond!"
    )

async def news(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send Forex news when /news is issued."""
    await update.message.reply_text(
        "📰 Forex News:\n\n"
        "🔹 USD/JPY: Trading at 149.50\n"
        "🔹 EUR/USD: Trading at 1.0870\n"
        "🔹 GBP/USD: Trading at 1.2650\n\n"
        "💡 Stay tuned for real-time updates!"
    )

async def analyze(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Analyze currency pairs when /analyze is issued."""
    await update.message.reply_text(
        "📈 Technical Analysis:\n\n"
        "🔹 EUR/USD: Bullish (RSI 65)\n"
        "🔹 GBP/USD: Neutral (RSI 50)\n"
        "🔹 USD/JPY: Bearish (RSI 35)\n\n"
        "💡 More detailed analysis coming soon!"
    )

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle any text message that isn't a command."""
    user_message = update.message.text
    await update.message.reply_text(
        f"📩 You said: \"{user_message}\"\n\n"
        "Try using /help to see available commands!"
    )

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle errors."""
    logger.warning(f"Update {update} caused error {context.error}")
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "⚠️ Sorry, something went wrong. Please try again later."
        )

def main() -> None:
    """Start the bot."""
    try:
        logger.info("Bot is starting...")
        
        # Create the Application
        application = Application.builder().token(TOKEN).build()

        # Add command handlers
        application.add_handler(CommandHandler("start", start))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("news", news))
        application.add_handler(CommandHandler("analyze", analyze))

        # Add message handler for non-command text
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

        # Add error handler
        application.add_error_handler(error_handler)

        logger.info("Bot is running successfully!")
        
        # Start the bot
        application.run_polling()

    except Exception as e:
        logger.error(f"Failed to start bot: {e}")
        raise

if __name__ == "__main__":
    main()
