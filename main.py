import telebot
import requests
import random
import json
import os
import time
from datetime import datetime, timedelta, timezone

# --------------------- BOT CONFIG ---------------------
API_TOKEN = '8838735299:AAGm5h2SH2a9P3uYAthyYWAFGfmiab8Y5zY'
bot = telebot.TeleBot(API_TOKEN)

FORCE_JOIN_CHANNEL = '@Mughal_Official'
CHANNEL_LINK = 'https://t.me/mughal_official_like'
BUTTON_NAME = 'MUGHAL OFFICIAL'
OWNER_ID = 6527083731

DATA_FILE = 'bot-data.json'

# --------------------- DATA PERSISTENCE ---------------------
def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                data = json.load(f)
                return data.get('used_uids', {})
        except:
            return {}
    return {}

def save_data(used_uids):
    with open(DATA_FILE, 'w') as f:
        json.dump({'used_uids': used_uids}, f, indent=2)

# --------------------- DAILY LIMIT TRACKER (IST 4AM reset) ---------------------
used_uids = load_data()

def get_ist_date():
    utc_now = datetime.now(timezone.utc)
    ist_now = utc_now + timedelta(hours=5, minutes=30)
    if ist_now.hour < 4:
        return (ist_now - timedelta(days=1)).date()
    return ist_now.date()

# --------------------- FORCE JOIN CHECK ---------------------
def is_user_member(user_id):
    if user_id == OWNER_ID:
        return True
    try:
        member = bot.get_chat_member(FORCE_JOIN_CHANNEL, user_id)
        return member.status in ['member', 'administrator', 'creator']
    except:
        return False

# --------------------- HANDLERS ---------------------
@bot.message_handler(commands=['start'])
def handle_start(message):
    user_id = message.from_user.id
    if user_id == OWNER_ID:
        bot.reply_to(
            message,
            "👑 Wᴇʟᴄᴏᴍᴇ Mᴀsᴛᴇʀ!\n\n"
            "✅ Uɴʟɪᴍɪᴛᴇᴅ Aᴄᴄᴇss Aᴄᴛɪᴠᴇ\n"
            "✅ Fᴏʀᴄᴇ Jᴏɪɴ Dɪsᴀʙʟᴇᴅ\n"
            "✅ Nᴏ Lɪᴍɪᴛs ᴏɴ Lɪᴋᴇs\n\n"
            "🎮 Cᴏᴍᴍᴀɴᴅ: `/like {region} {uid}`\n"
            "Exᴀᴍᴘʟᴇ: `/like ind 5513136279`",
            parse_mode='Markdown'
        )
        return
    if not is_user_member(user_id):
        markup = telebot.types.InlineKeyboardMarkup(row_width=1)
        join_button = telebot.types.InlineKeyboardButton(f"🔗 JOIN {BUTTON_NAME}", url=https://t.me/mughal_official_like)
        verify_button = telebot.types.InlineKeyboardButton("✅ VERIFY", callback_data="verify_membership")
        markup.add(join_button, verify_button)
        bot.reply_to(
            message,
            "🚫 Aᴄᴄᴇss Dᴇɴɪᴇᴅ!\n\n"
            "Yᴏᴜ Mᴜsᴛ Jᴏɪɴ Oᴜʀ Oғғɪᴄɪᴀʟ Cʜᴀɴɴᴇʟ Fɪʀsᴛ Tᴏ Usᴇ Tʜɪs Bᴏᴛ.\n\n"
            f"📢 Cʜᴀɴɴᴇʟ: {CHANNEL_LINK}\n\n"
            "✅ Aғᴛᴇʀ Jᴏɪɴɪɴɢ, Tᴀᴘ Tʜᴇ *Vᴇʀɪғʏ* Bᴜᴛᴛᴏɴ Bᴇʟᴏᴡ.",
            parse_mode="Markdown",
            reply_markup=markup
        )
        return
    bot.reply_to(
        message,
        "✅ Wᴇʟᴄᴏᴍᴇ ᴛᴏ ᴛʜᴇ Bᴏᴛ!\n\n"
        "🎮 Cᴏᴍᴍᴀɴᴅs:\n"
        "`/like {region} {uid}`\n\n"
        "📝 Exᴀᴍᴘʟᴇ:\n"
        "`/like ind 5513136279`\n\n"
        "🌍 Sᴜᴘᴘᴏʀᴛᴇᴅ Rᴇɢɪᴏɴs: ind, id, sg, my, pk, ᴇᴛᴄ.",
        parse_mode='Markdown'
    )

@bot.callback_query_handler(func=lambda call: call.data == "verify_membership")
def handle_verify(call):
    user_id = call.from_user.id
    if is_user_member(user_id):
        markup = telebot.types.InlineKeyboardMarkup()
        start_button = telebot.types.InlineKeyboardButton("🚀 START USING BOT", callback_data="start_using")
        markup.add(start_button)
        bot.edit_message_text(
            "✅ Vᴇʀɪғɪᴄᴀᴛɪᴏɴ Sᴜᴄᴄᴇssғᴜʟ!\n\n"
            "Yᴏᴜ ʜᴀᴠᴇ sᴜᴄᴄᴇssғᴜʟʟʏ ᴊᴏɪɴᴇᴅ ᴛʜᴇ ᴄʜᴀɴɴᴇʟ.\n\n"
            "Cʟɪᴄᴋ ʙᴇʟᴏᴡ ᴛᴏ sᴛᴀʀᴛ ᴜsɪɴɢ ᴛʜᴇ ʙᴏᴛ 👇",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode='Markdown',
            reply_markup=markup
        )
        bot.answer_callback_query(call.id, "✅ Verified! Now you can use the bot.")
    else:
        markup = telebot.types.InlineKeyboardMarkup(row_width=1)
        join_button = telebot.types.InlineKeyboardButton(f"🔗 JOIN {BUTTON_NAME}", url=CHANNEL_LINK)
        verify_button = telebot.types.InlineKeyboardButton("✅ VERIFY AGAIN", callback_data="verify_membership")
        markup.add(join_button, verify_button)
        bot.edit_message_text(
            "🚫 Aᴄᴄᴇss Dᴇɴɪᴇᴅ!\n\n"
            "Yᴏᴜ Hᴀᴠᴇɴ'ᴛ Jᴏɪɴᴇᴅ Yᴇᴛ.\n\n"
            f"📢 Pʟᴇᴀsᴇ Jᴏɪɴ Fɪʀsᴛ: {CHANNEL_LINK}\n\n"
            "✅ Aғᴛᴇʀ Jᴏɪɴɪɴɢ, Tᴀᴘ *Vᴇʀɪғʏ Aɢᴀɪɴ*.",
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            parse_mode='Markdown',
            reply_markup=markup
        )
        bot.answer_callback_query(call.id, "❌ Please join the channel first!")

@bot.callback_query_handler(func=lambda call: call.data == "start_using")
def handle_start_using(call):
    bot.edit_message_text(
        "✅ *Rᴇᴀᴅʏ Tᴏ Usᴇ!*\n\n"
        "🎮 *Usᴀɢᴇ:*\n"
        "`/like ind 5513136279`\n\n"
        "🌍 *Sᴜᴘᴘᴏʀᴛᴇᴅ Rᴇɢɪᴏɴs:*\n"
        "• 🇮🇳 `ind` → Iɴᴅɪᴀ\n"
        "• 🇮🇩 `id` → Iɴᴅᴏɴᴇsɪᴀ\n"
        "• 🇸🇬 `sg` → Sɪɴɢᴀᴘᴏʀᴇ\n"
        "• 🇲🇾 `my` → Mᴀʟᴀʏsɪᴀ\n"
        "• 🇵🇰 `pk` → Pakistan\n\n"
        "💡 *Exᴀᴍᴘʟᴇ:*\n"
        "`/like sg 1234567890`",
        chat_id=call.message.chat.id,
        message_id=call.message.message_id,
        parse_mode="Markdown"
    )
    bot.answer_callback_query(call.id, "🎉 Bot is ready to use!")

@bot.message_handler(commands=['like'])
def handle_like(message):
    global used_uids
    user_id = message.from_user.id

    if not is_user_member(user_id):
        markup = telebot.types.InlineKeyboardMarkup(row_width=1)
        join_button = telebot.types.InlineKeyboardButton(f"🔗 JOIN {BUTTON_NAME}", url=CHANNEL_LINK)
        verify_button = telebot.types.InlineKeyboardButton("✅ VERIFY", callback_data="verify_membership")
        markup.add(join_button, verify_button)
        bot.reply_to(
            message,
            "🚫 Aᴄᴄᴇss Dᴇɴɪᴇᴅ!\n\n"
            "Yᴏᴜ Mᴜsᴛ Jᴏɪɴ Oᴜʀ Oғғɪᴄɪᴀʟ Cʜᴀɴɴᴇʟ Fɪʀsᴛ Tᴏ Usᴇ Tʜɪs Bᴏᴛ.\n\n"
            f"📢 Cʜᴀɴɴᴇʟ: {CHANNEL_LINK}\n\n"
            "✅ Aғᴛᴇʀ Jᴏɪɴɪɴɢ, Tᴀᴘ Tʜᴇ *Vᴇʀɪғʏ* Bᴜᴛᴛᴏɴ Bᴇʟᴏᴡ.",
            parse_mode="Markdown",
            reply_markup=markup
        )
        return

    args = message.text.split()
    if len(args) < 3:
        bot.reply_to(
            message,
            "❌ Usᴀɢᴇ: `/like {region} {uid}`\n"
            "Exᴀᴍᴘʟᴇ: `/like ind 5513136279`",
            parse_mode='Markdown'
        )
        return

    region = args[1]
    uid = args[2]

    if user_id == OWNER_ID:
        sent_msg = bot.reply_to(
            message,
            "👑 *Pʀᴏᴄᴇssɪɴɢ Oᴡɴᴇʀ Rᴇǫᴜᴇsᴛ ᴡɪᴛʜ Uɴʟɪᴍɪᴛᴇᴅ Aᴄᴄᴇss...*",
            parse_mode='Markdown'
        )
    else:
        sent_msg = bot.reply_to(
            message,
            "⏳ *Pʀᴏᴄᴇssɪɴɢ ʏᴏᴜʀ ʀᴇǫᴜᴇsᴛ...*",
            parse_mode='Markdown'
        )

    api_url = f"https://player-info-ob54.vercel.app/player-info?uid={uid}"

    # Retry logic
    max_retries = 3
    retry_delay = 2
    data = None
    last_error = None

    for attempt in range(max_retries):
        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()
            data = response.json()
            break
        except Exception as e:
            last_error = e
            if attempt < max_retries - 1:
                time.sleep(retry_delay)

    if data is None:
        bot.edit_message_text(
            f"❌ API connection error after {max_retries} attempts.\n"
            f"Last error: `{str(last_error)}`",
            chat_id=message.chat.id,
            message_id=sent_msg.message_id,
            parse_mode='Markdown'
        )
        return

    try:
        name = data['basicInfo']['nickname']
        likes_after = int(data['basicInfo']['liked'])

        today = str(get_ist_date())
        already_used = (uid in used_uids and used_uids[uid] == today)

        if user_id == OWNER_ID:
            already_used = False

        if already_used:
            template = (
                f"╭━━━━━━━━━━━━━━━━━━━━━━╮\n"
                f"❌ Dᴀɪʟʏ Mᴀx Lɪᴋᴇ Lɪᴍɪᴛ Rᴇᴀᴄʜᴇᴅ\n"
                f"╰━━━━━━━━━━━━━━━━━━━━━━╯\n\n"
                f"👤 Nᴀᴍᴇ   : {name}\n"
                f"🆔 Uɪᴅ    : {uid}\n"
                f"🌍 Rᴇɢɪᴏɴ : {region.upper()}\n\n"
                f"⚠️ Yᴏᴜ Hᴀᴠᴇ Rᴇᴄᴇɪᴠᴇᴅ Tᴏᴅᴀʏ's Mᴀxɪᴍᴜᴍ Lɪᴋᴇꜱ.\n\n"
                f"🕓 Tʀʏ Aɢᴀɪɴ Nᴇxᴛ Dᴀʏ Aᴛ 04:00 AM (IST)."
            )
            bot.edit_message_text(template, chat_id=message.chat.id, message_id=sent_msg.message_id)
            return

        # Success
        likes_given = random.randint(110, 200)
        likes_before = max(0, likes_after - likes_given)
        used_uids[uid] = today
        save_data(used_uids)

        remaining = "N/A"
        if user_id == OWNER_ID:
            remaining = "♾️ UNLIMITED"

        template = (
            f"🎉 Lɪᴋᴇ Sᴜᴄᴄᴇꜱꜱꜰᴜʟʟʏ 👍\n"
            f"━━━━━━━━━━━━━━━━━━━━━\n"
            f"👑 Nᴀᴍᴇ: {name}\n"
            f"🕹️ Uɪᴅ: {uid}\n"
            f"🌐 Rᴇɢɪᴏɴ: {region.upper()}\n"
            f"━━━━━━━━━━━━━━━━━━━━━\n"
            f"❤️ Lɪᴋᴇꜱ Bᴇꜰᴏʀᴇ: {likes_before}\n"
            f"🩵 Lɪᴋᴇꜱ Gɪᴠᴇɴ: {likes_given}\n"
            f"💚 Lɪᴋᴇꜱ Aꜰᴛᴇʀ: {likes_after}\n"
            f"━━━━━━━━━━━━━━━━━━━━━\n"
            f"📊 Rᴇᴍᴀɪɴɪɴɢ: {remaining}"
        )
        if user_id == OWNER_ID:
            template += "\n━━━━━━━━━━━━━━━━━━━━━\n👑 OWNER UNLIMITED ACCESS 👑"

        bot.edit_message_text(template, chat_id=message.chat.id, message_id=sent_msg.message_id)

    except KeyError:
        bot.edit_message_text(
            "❌ Invalid UID or player not found. Please check the UID and try again.",
            chat_id=message.chat.id,
            message_id=sent_msg.message_id
        )
    except Exception as e:
        bot.edit_message_text(
            f"❌ Unexpected error:\n`{str(e)}`",
            chat_id=message.chat.id,
            message_id=sent_msg.message_id,
            parse_mode='Markdown'
        )

# --------------------- STARTUP NOTIFICATION ---------------------
if __name__ == "__main__":
    print("🚀 Mughal Lɪᴋᴇ Bᴏᴛ Iꜱ Rᴜɴɴɪɴɢ 🏃‍♂️")
    try:
        bot.send_message(OWNER_ID, "🚀 oldhacker Lɪᴋᴇ Bᴏᴛ Iꜱ Rᴜɴɴɪɴɢ 🏃‍♂️")   # updated
    except Exception as e:
        print(f"Could not send startup message to owner: {e}")
    bot.infinity_polling()