import os
import logging
import time
from datetime import datetime
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Get bot token from environment variable
TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')

# Trading signals data (In a real bot, you'd fetch this from an API)
FOREX_SIGNALS = {
    'EURUSD': {
        'price': '1.0892',
        'signal': 'BUY',
        'tp': '1.0950',
        'sl': '1.0850',
        'time': '12:30 UTC'
    },
    'GBPUSD': {
        'price': '1.2684',
        'signal': 'SELL',
        'tp': '1.2620',
        'sl': '1.2720',
        'time': '12:30 UTC'
    },
    'USDJPY': {
        'price': '154.72',
        'signal': 'BUY',
        'tp': '155.50',
        'sl': '154.20',
        'time': '12:30 UTC'
    }
}

# User data storage (in production, use a database)
user_data = {}

# --------------------- COMMAND HANDLERS ---------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a welcome message when /start is issued"""
    user = update.effective_user
    welcome_message = (
        f"👋 Welcome {user.first_name}!\n\n"
        "📊 This bot provides FREE Forex trading signals.\n\n"
        "🔹 /signals - Get latest trading signals\n"
        "🔹 /forex - View all forex pairs\n"
        "🔹 /trend - Check market trend\n"
        "🔹 /pips - Calculate your profit/loss\n"
        "🔹 /risk - Risk management calculator\n"
        "🔹 /news - Latest forex news (demo)\n"
        "🔹 /help - Show all commands\n\n"
        "⚠️ Disclaimer: Trading involves risk. Use signals at your own discretion."
    )
    
    keyboard = [
        [InlineKeyboardButton("📈 Get Signals", callback_data='signals')],
        [InlineKeyboardButton("📊 Currency Converter", callback_data='converter')],
        [InlineKeyboardButton("⚡ Quick Tools", callback_data='tools')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(welcome_message, reply_markup=reply_markup)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a help message"""
    help_text = (
        "📚 **Available Commands:**\n\n"
        "/start - Start the bot\n"
        "/signals - Get latest forex signals\n"
        "/forex - View all forex pairs\n"
        "/trend - Check market trend\n"
        "/pips - Calculate pip value\n"
        "/risk - Risk management calculator\n"
        "/news - Latest forex news\n"
        "/about - About this bot\n"
        "/help - Show this help message"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def signals(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show current forex signals"""
    signal_message = "📊 **LIVE FOREX SIGNALS**\n\n"
    signal_message += "━━━━━━━━━━━━━━━━━━\n"
    
    for pair, data in FOREX_SIGNALS.items():
        emoji = "🟢" if data['signal'] == 'BUY' else "🔴"
        signal_message += (
            f"{emoji} **{pair}**\n"
            f"   Price: {data['price']}\n"
            f"   Signal: {data['signal']}\n"
            f"   TP: {data['tp']} | SL: {data['sl']}\n"
            f"   Time: {data['time']}\n\n"
        )
    
    signal_message += "━━━━━━━━━━━━━━━━━━\n"
    signal_message += "⚠️ *Risk Warning: Past performance is not indicative of future results.*"
    
    await update.message.reply_text(signal_message, parse_mode='Markdown')

async def forex(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show all forex pairs with current prices"""
    pairs_message = "💱 **MAJOR FOREX PAIRS**\n\n"
    pairs_data = {
        'EUR/USD': '1.0892 📈 +0.12%',
        'GBP/USD': '1.2684 📉 -0.08%',
        'USD/JPY': '154.72 📈 +0.15%',
        'AUD/USD': '0.6545 📉 -0.05%',
        'USD/CAD': '1.3750 📈 +0.10%',
        'NZD/USD': '0.6012 📉 -0.07%'
    }
    
    for pair, value in pairs_data.items():
        pairs_message += f"• {pair}: {value}\n"
    
    pairs_message += "\n🔄 Last updated: " + datetime.now().strftime("%H:%M UTC")
    await update.message.reply_text(pairs_message)

async def trend(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show market trend analysis"""
    trend_message = (
        "📈 **MARKET TREND ANALYSIS**\n\n"
        "🔹 **EURUSD**: Bullish - Breaking resistance at 1.0900\n"
        "🔹 **GBPUSD**: Bearish - Testing support at 1.2650\n"
        "🔹 **USDJPY**: Bullish - Uptrend continues\n"
        "🔹 **AUDUSD**: Neutral - Consolidation phase\n\n"
        "📊 **Key Levels to Watch:**\n"
        "• EURUSD Support: 1.0850 | Resistance: 1.0950\n"
        "• GBPUSD Support: 1.2620 | Resistance: 1.2720\n"
        "• USDJPY Support: 154.20 | Resistance: 155.50\n\n"
        "⏰ Analysis updated: " + datetime.now().strftime("%H:%M UTC")
    )
    await update.message.reply_text(trend_message, parse_mode='Markdown')

async def pips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Pip calculator"""
    calc_message = (
        "📐 **PIP CALCULATOR**\n\n"
        "To calculate your profit/loss:\n\n"
        "📌 **Formula:**\n"
        "Pip Value = (Pip Size × Trade Size) / Exchange Rate\n\n"
        "📝 **Example:**\n"
        "• Pair: EURUSD\n"
        "• Entry: 1.0890\n"
        "• Exit: 1.0900\n"
        "• Trade Size: 1 Standard Lot (100,000 units)\n"
        "• Profit: 10 pips = $100\n\n"
        "💡 Send /calculate [entry] [exit] [lots]\n"
        "Example: /calculate 1.0890 1.0900 1"
    )
    await update.message.reply_text(calc_message, parse_mode='Markdown')

async def calculate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Calculate pip profit/loss"""
    try:
        args = context.args
        if len(args) < 3:
            await update.message.reply_text("❌ Usage: /calculate [entry] [exit] [lots]")
            return
        
        entry = float(args[0])
        exit_price = float(args[1])
        lots = float(args[2])
        
        pip_diff = abs(exit_price - entry) * 10000
        profit = pip_diff * lots * 10  # $10 per pip per standard lot
        
        direction = "✅ PROFIT" if exit_price > entry else "❌ LOSS"
        
        result = (
            f"📊 **TRADE CALCULATION**\n\n"
            f"Entry: {entry}\n"
            f"Exit: {exit_price}\n"
            f"Lots: {lots}\n"
            f"Pips: {pip_diff:.1f}\n"
            f"{direction}: ${profit:.2f}"
        )
        await update.message.reply_text(result, parse_mode='Markdown')
    except ValueError:
        await update.message.reply_text("❌ Please use numbers only. Example: /calculate 1.0890 1.0900 1")

async def risk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Risk management calculator"""
    risk_message = (
        "🛡️ **RISK MANAGEMENT CALCULATOR**\n\n"
        "🔹 **Position Sizing Formula:**\n"
        "Position Size = (Account Risk × Account Balance) / (Stop Loss × Pip Value)\n\n"
        "📊 **Example:**\n"
        "• Account Balance: $10,000\n"
        "• Risk per trade: 2%\n"
        "• Stop Loss: 20 pips\n"
        "• Position Size: $10,000 × 0.02 / 20 = 10 micro lots\n\n"
        "💡 Send /positionsize [balance] [risk%] [sl_pips]\n"
        "Example: /positionsize 10000 2 20"
    )
    await update.message.reply_text(risk_message, parse_mode='Markdown')

async def positionsize(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Calculate position size"""
    try:
        args = context.args
        if len(args) < 3:
            await update.message.reply_text("❌ Usage: /positionsize [balance] [risk%] [sl_pips]")
            return
        
        balance = float(args[0])
        risk_percent = float(args[1]) / 100
        sl_pips = float(args[2])
        
        risk_amount = balance * risk_percent
        position_size = risk_amount / (sl_pips * 10)  # $10 per pip per standard lot
        
        result = (
            f"📊 **POSITION SIZE CALCULATOR**\n\n"
            f"Balance: ${balance:,.2f}\n"
            f"Risk: {risk_percent * 100}%\n"
            f"Stop Loss: {sl_pips} pips\n"
            f"Risk Amount: ${risk_amount:,.2f}\n"
            f"**Position Size: {position_size:.2f} standard lots**\n"
            f"= {position_size * 10:.1f} mini lots\n"
            f"= {position_size * 100:.0f} micro lots"
        )
        await update.message.reply_text(result, parse_mode='Markdown')
    except ValueError:
        await update.message.reply_text("❌ Please use numbers only. Example: /positionsize 10000 2 20")

async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show forex news (demo)"""
    news_message = (
        "📰 **FOREX NEWS - LIVE UPDATES**\n\n"
        "🔹 **USD** - FOMC Minutes Released: Hawkish tone supports dollar\n"
        "🔹 **EUR** - ECB Signals Rate Cuts: Euro weakens\n"
        "🔹 **GBP** - UK Inflation Data: Better than expected\n"
        "🔹 **JPY** - BoJ Intervention Warning: Yen strengthens\n\n"
        "📅 **Upcoming Events:**\n"
        "• 13:30 UTC - US GDP Data\n"
        "• 14:00 UTC - Consumer Confidence\n"
        "• 15:00 UTC - Fed Speech\n\n"
        "⏰ Last updated: " + datetime.now().strftime("%H:%M UTC")
    )
    await update.message.reply_text(news_message, parse_mode='Markdown')

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """About the bot"""
    about_message = (
        "ℹ️ **ABOUT THIS BOT**\n\n"
        "🤖 **Forex Signal Bot v1.0**\n\n"
        "📊 Features:\n"
        "• Real-time forex signals\n"
        "• Currency pair tracking\n"
        "• Pip calculator\n"
        "• Risk management tools\n"
        "• Market trend analysis\n"
        "• Forex news updates\n\n"
        "⚠️ **Disclaimer:**\n"
        "This bot provides educational information only.\n"
        "Not financial advice. Trade at your own risk.\n\n"
        "📧 Support: @YourSupportHandle"
    )
    await update.message.reply_text(about_message, parse_mode='Markdown')

# --------------------- CALLBACK QUERY HANDLERS ---------------------

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button presses"""
    query = update.callback_query
    await query.answer()
    
    if query.data == 'signals':
        await signals(update, context)
    
    elif query.data == 'converter':
        conv_message = (
            "💱 **CURRENCY CONVERTER**\n\n"
            "Send: /convert [amount] [from] [to]\n\n"
            "Example: /convert 100 USD EUR\n"
            "💡 Supported: USD, EUR, GBP, JPY, AUD, CAD, CHF"
        )
        await query.edit_message_text(conv_message, parse_mode='Markdown')
    
    elif query.data == 'tools':
        tools_message = (
            "⚡ **QUICK TOOLS**\n\n"
            "🔹 /pips - Pip Calculator\n"
            "🔹 /risk - Risk Management\n"
            "🔹 /trend - Market Trend\n"
            "🔹 /forex - All Forex Pairs\n\n"
            "📊 **Need a quick trade analysis?**\n"
            "Send: /calculate [entry] [exit] [lots]"
        )
        await query.edit_message_text(tools_message, parse_mode='Markdown')

# --------------------- MESSAGE HANDLERS ---------------------

async def convert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Currency converter (demo)"""
    try:
        args = context.args
        if len(args) < 3:
            await update.message.reply_text("❌ Usage: /convert [amount] [from] [to]\nExample: /convert 100 USD EUR")
            return
        
        amount = float(args[0])
        from_currency = args[1].upper()
        to_currency = args[2].upper()
        
        # Demo conversion rates
        rates = {
            'USD': 1.0,
            'EUR': 0.92,
            'GBP': 0.79,
            'JPY': 154.72,
            'AUD': 1.53,
            'CAD': 1.38,
            'CHF': 0.91
        }
        
        if from_currency not in rates or to_currency not in rates:
            await update.message.reply_text("❌ Unsupported currency. Supported: USD, EUR, GBP, JPY, AUD, CAD, CHF")
            return
        
        converted = amount * rates[to_currency] / rates[from_currency]
        
        result = f"💱 **CONVERSION**\n\n{amount} {from_currency} = {converted:.2f} {to_currency}"
        await update.message.reply_text(result, parse_mode='Markdown')
    except ValueError:
        await update.message.reply_text("❌ Please enter a valid amount")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle regular text messages"""
    text = update.message.text.lower()
    
    if 'hello' in text or 'hi' in text:
        await update.message.reply_text("👋 Hello! Use /start to see available commands.")
    elif 'signal' in text:
        await signals(update, context)
    elif 'help' in text:
        await help_command(update, context)
    else:
        await update.message.reply_text(
            "❓ I didn't understand that. Type /help to see all commands."
        )

# --------------------- ERROR HANDLER ---------------------

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors"""
    logger.warning(f'Update {update} caused error {context.error}')

# --------------------- MAIN FUNCTION ---------------------

def main():
    """Start the bot"""
    # Create application
    application = Application.builder().token(TOKEN).build()

    # Add command handlers
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('help', help_command))
    application.add_handler(CommandHandler('signals', signals))
    application.add_handler(CommandHandler('forex', forex))
    application.add_handler(CommandHandler('trend', trend))
    application.add_handler(CommandHandler('pips', pips))
    application.add_handler(CommandHandler('calculate', calculate))
    application.add_handler(CommandHandler('risk', risk))
    application.add_handler(CommandHandler('positionsize', positionsize))
    application.add_handler(CommandHandler('news', news))
    application.add_handler(CommandHandler('about', about))
    application.add_handler(CommandHandler('convert', convert))
    
    # Add callback query handler for buttons
    application.add_handler(CallbackQueryHandler(button_handler))
    
    # Add text handler
    application.add_handler(MessageHandler(None, handle_text))
    
    # Register error handler
    application.add_error_handler(error_handler)

    # Start the bot
    print("🤖 Bot is starting...")
    application.run_polling()

if __name__ == '__main__':
    main()
