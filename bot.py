import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters,
    ContextTypes,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
ADMIN_ID = os.environ.get("ADMIN_ID")  # Optional: administrator Telegram ID

# ========== Music Knowledge Base ==========
MUSIC_INFO = {
    "notes": "🎵 Basic Music Theory: There are 7 natural notes (C D E F G A B), with sharps/flats between them. An octave contains 12 semitones.",
    "rhythm": "🥁 Rhythm: Beat is the pulse of music. Common time signatures include 4/4 (four beats per measure), 3/4 (waltz), 6/8 (compound meter).",
    "scale": "🎼 Scales: Major scale pattern is whole-whole-half-whole-whole-whole-half. Minor scales include natural, harmonic, and melodic minor.",
    "chord": "🎹 Chords: Triads consist of three notes. Major triad = root + major third + perfect fifth. Minor triad = root + minor third + perfect fifth.",
}

INSTRUMENTS = {
    "piano": "🎹 Piano: A keyboard instrument with 88 keys (52 white, 36 black). Range spans 7+ octaves. Suitable for beginners, trains both hands and sight-reading.",
    "guitar": "🎸 Guitar: 6 strings, standard tuning EADGBE. Common types include classical, acoustic, and electric. Focus on chord transitions and rhythm first.",
    "violin": "🎻 Violin: 4 strings, tuned GDAE. No fixed frets, requires precise intonation. Bow control is key to tone quality.",
    "drums": "🥁 Drums: Core of rhythm section. Learn basic rudiments (single stroke, double stroke, paradiddle) first, then apply to grooves.",
    "flute": "🪈 Flute: Woodwind instrument, produces sound by air column vibration. Focus on breath control and embouchure.",
}

LEARNING_TIPS = [
    "🎯 Practice 15-30 minutes daily rather than 2 hours once a week—consistency beats intensity.",
    "🎧 Listen before you play: learn to sing the phrase first, then play it on your instrument.",
    "📝 Use a metronome: start slow (60 BPM), increase by 5 BPM only after clean playing.",
    "🔁 Isolate difficult passages: practice only the 2-3 measures you stumble on, not the whole piece from start to finish.",
    "🎤 Record yourself: playback reveals rhythm and intonation issues you don't notice while playing.",
    "🧠 Mental practice: visualize fingerings and note sequences without the instrument—proven to improve retention.",
]

FAQ = {
    "age": "❓ Is it too late to learn music as an adult? Not at all. Adult learners have stronger comprehension and self-discipline. Many start after 30 and progress rapidly.",
    "instrument": "❓ Which instrument should I start with? Piano or guitar are most beginner-friendly. Choose based on the timbre you love—you'll practice more.",
    "time": "❓ How long until I can play a song? With 20 minutes daily, you can play simple melodies in 2-4 weeks, and accompaniment in 2-3 months.",
    "theory": "❓ Do I need music theory? Basic theory (note values, scales, chords) helps you learn faster, but you can start playing first and learn theory alongside.",
    "practice": "❓ How should I practice effectively? Slow practice + segmented practice + recording review + metronome. Don't rush through whole pieces.",
}

NEWS = (
    "📰 Music News & Announcements\n\n"
    "• This bot is continuously updated with music learning resources\n"
    "• New instrument guides and practice tips added regularly\n"
    "• Use /contact to send suggestions or questions\n"
    "• Use /about for bot information"
)

ABOUT = (
    "🎵 Kendine Muzisyen\n\n"
    "A music learning assistant bot providing:\n"
    "• Music theory basics\n"
    "• Instrument introductions\n"
    "• Practice tips\n"
    "• FAQ answers\n"
    "• Contact & feedback\n\n"
    "Version 1.0 | Powered by Railway"
)


# ========== Command Handlers ==========

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Welcome new users + main menu."""
    user = update.effective_user
    name = user.first_name or "friend"
    welcome = (
        f"👋 Welcome, {name}!\n\n"
        "I'm **Kendine Muzisyen**, your music learning assistant.\n\n"
        "Here's what I can do:\n"
        "🎵 /info — Music knowledge\n"
        "🎸 /instruments — Instrument guides\n"
        "📚 /resources — Learning resources\n"
        "💡 /tips — Practice tips\n"
        "❓ /faq — Frequently asked questions\n"
        "📰 /news — News & announcements\n"
        "📩 /contact — Contact administrator\n"
        "ℹ️ /about — About this bot\n\n"
        "Or just type a keyword like 'piano', 'rhythm', 'practice'."
    )
    await update.message.reply_text(welcome, parse_mode="Markdown")


async def info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎵 **Music Knowledge**\n\n"
        "Choose a topic:\n"
        "/notes — Notes & intervals\n"
        "/rhythm — Rhythm & meter\n"
        "/scale — Scales\n"
        "/chord — Chords\n\n"
        "Or type the keyword directly."
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def notes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MUSIC_INFO["notes"])


async def rhythm(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MUSIC_INFO["rhythm"])


async def scale(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MUSIC_INFO["scale"])


async def chord(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MUSIC_INFO["chord"])


async def instruments(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎸 **Instrument Guides**\n\n"
        "Choose an instrument:\n"
        "/piano — Piano\n"
        "/guitar — Guitar\n"
        "/violin — Violin\n"
        "/drums — Drums\n"
        "/flute — Flute\n\n"
        "Or type the instrument name."
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def piano(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(INSTRUMENTS["piano"])


async def guitar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(INSTRUMENTS["guitar"])


async def violin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(INSTRUMENTS["violin"])


async def drums(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(INSTRUMENTS["drums"])


async def flute(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(INSTRUMENTS["flute"])


async def resources(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📚 **Music Education Resources**\n\n"
        "• **Theory**: musictheory.net (free lessons & exercises)\n"
        "• **Ear Training**: functionaleartrainer.com\n"
        "• **Sheet Music**: imslp.org (public domain scores)\n"
        "• **Practice Tools**: metronomeonline.com\n"
        "• **Video Lessons**: YouTube channels like 'GuitarLessons365', 'Hoffman Academy'\n\n"
        "Use /tips for practice methods."
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def tips(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "💡 **Practice Tips**\n\n" + "\n\n".join(LEARNING_TIPS)
    await update.message.reply_text(text, parse_mode="Markdown")


async def faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "❓ **Frequently Asked Questions**\n\n"
        "/faq_age — Is it too late to learn?\n"
        "/faq_instrument — Which instrument to start?\n"
        "/faq_time — How long to play a song?\n"
        "/faq_theory — Do I need theory?\n"
        "/faq_practice — How to practice effectively?"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def faq_age(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(FAQ["age"])


async def faq_instrument(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(FAQ["instrument"])


async def faq_time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(FAQ["time"])


async def faq_theory(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(FAQ["theory"])


async def faq_practice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(FAQ["practice"])


async def news(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(NEWS)


async def contact(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = (
        "📩 **Contact Administrator**\n\n"
        "Send your question or suggestion directly to the administrator:\n"
        "Use: `/send Your message here`\n\n"
        f"Your Telegram ID: `{user.id}`"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def send_to_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    msg = " ".join(context.args) if context.args else ""
    if not msg:
        await update.message.reply_text("Please use: /send Your message")
        return

    if ADMIN_ID:
        try:
            await context.bot.send_message(
                chat_id=int(ADMIN_ID),
                text=f"📩 Message from {user.first_name} (ID: {user.id}):\n\n{msg}",
            )
            await update.message.reply_text("✅ Your message has been sent to the administrator.")
        except Exception as e:
            logger.error(f"Failed to send to admin: {e}")
            await update.message.reply_text("⚠️ Unable to deliver. Please try again later.")
    else:
        await update.message.reply_text(
            "✅ Message received. Administrator will review it.\n"
            "(ADMIN_ID not configured; message logged only.)"
        )
        logger.info(f"Contact from {user.id} ({user.first_name}): {msg}")


async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(ABOUT)


# ========== Keyword Auto-Reply ==========

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (update.message.text or "").lower()

    keyword_map = {
        "note": MUSIC_INFO["notes"],
        "rhythm": MUSIC_INFO["rhythm"],
        "scale": MUSIC_INFO["scale"],
        "chord": MUSIC_INFO["chord"],
        "piano": INSTRUMENTS["piano"],
        "guitar": INSTRUMENTS["guitar"],
        "violin": INSTRUMENTS["violin"],
        "drum": INSTRUMENTS["drums"],
        "flute": INSTRUMENTS["flute"],
        "practice": "\n\n".join(LEARNING_TIPS),
        "tip": "\n\n".join(LEARNING_TIPS),
    }

    for key, reply in keyword_map.items():
        if key in text:
            await update.message.reply_text(reply)
            return

    await update.message.reply_text(
        "I didn't understand that. Try /start to see all commands, "
        "or type a music keyword like 'piano', 'rhythm', 'practice'."
    )


# ========== Main ==========

def main():
    if not TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN environment variable is not set!")
        return

    app = Application.builder().token(TOKEN).build()

    # Command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("info", info))
    app.add_handler(CommandHandler("notes", notes))
    app.add_handler(CommandHandler("rhythm", rhythm))
    app.add_handler(CommandHandler("scale", scale))
    app.add_handler(CommandHandler("chord", chord))
    app.add_handler(CommandHandler("instruments", instruments))
    app.add_handler(CommandHandler("piano", piano))
    app.add_handler(CommandHandler("guitar", guitar))
    app.add_handler(CommandHandler("violin", violin))
    app.add_handler(CommandHandler("drums", drums))
    app.add_handler(CommandHandler("flute", flute))
    app.add_handler(CommandHandler("resources", resources))
    app.add_handler(CommandHandler("tips", tips))
    app.add_handler(CommandHandler("faq", faq))
    app.add_handler(CommandHandler("faq_age", faq_age))
    app.add_handler(CommandHandler("faq_instrument", faq_instrument))
    app.add_handler(CommandHandler("faq_time", faq_time))
    app.add_handler(CommandHandler("faq_theory", faq_theory))
    app.add_handler(CommandHandler("faq_practice", faq_practice))
    app.add_handler(CommandHandler("news", news))
    app.add_handler(CommandHandler("contact", contact))
    app.add_handler(CommandHandler("send", send_to_admin))
    app.add_handler(CommandHandler("about", about))

    # Keyword auto-reply
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Kendine Muzisyen bot is starting...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
