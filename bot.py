cat << 'EOF' > bot.py
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Aapka Bot Token
API_TOKEN = '8747911541:AAHmPkz8JXOJ-GpZyRbuoUJxTKBcMkHJpi4'

bot = telebot.TeleBot(API_TOKEN)
user_data = {}

def get_welcome_text(first_name, username, chat_id):
    username_text = f"@{username}" if username else "-"
    return (
        f"🌐 𝐖𝐄𝐋𝐂𝐎𝐌𝐄 𝐓𝐎 ~  SILENT BANNER GROUP ⚡️\n"
        f"╭───────────────➤\n"
        f"💠 𝐌𝐘 𝐍𝐀𝐌Ｅ : SILENT BANNER 🐿️\n"
        f"👑 𝐎𝐖𝐍𝐄Ｒ  𝐓𝐇𝐈𝐒 𝐆𝐑𝐎𝐔𝐏\n"
        f"🛰 𝐒𝐓𝐀𝐓𝐔𝐒 : 100% 𝐖𝐎𝐑𝐊𝐈𝐍𝐆 ✅\n"
        f"╰───────────────➤\n"
        f"❤️‍🩹 !~ 𝐄𝐍𝐎𝐋𝐀 ❤️‍🩹\n\n"
        f"🎮 𝐍𝐄𝐖 𝐌𝐄𝐌𝐁𝐄𝐑 𝐈𝐍𝐅𝐎 ⤵️\n"
        f"👤 Name : {first_name}  \n"
        f"🔗 Username : {username_text}  \n"
        f"🆔 Chat ID : {chat_id}  \n\n"
        f"🎮 𝐈𝐅 𝐘𝐎𝐔 𝐇𝐀𝐕Ｅ 𝐀𝐍𝐘 𝐏𝐑𝐎𝐁 L𝐄𝐌  \n"
        f"💬 𝐌𝐄𝐒𝐒𝐀𝐆𝐄 𝐀𝐃𝐌𝐈𝐍 :-)"
    )

@bot.message_handler(commands=['start'])
def start_command(message):
    chat_id = message.chat.id
    user = message.from_user
    welcome_msg = get_welcome_text(user.first_name, user.username, user.id)
    bot.send_message(chat_id, welcome_msg)
    msg = bot.send_message(chat_id, "📝 **Submit target username:**", parse_mode="Markdown")
    bot.register_next_step_handler(msg, process_target_username)

def process_target_username(message):
    chat_id = message.chat.id
    target = message.text
    if target.startswith('/'):
        bot.send_message(chat_id, "Please valid username enter karein.")
        return
    user_data[chat_id] = target
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("❄️ Freeze", callback_data="freeze_action"))
    bot.send_message(
        chat_id, 
        f"Target Username **{target}** receive ho gaya hai.\n\nNeeche diye gaye **Freeze** button par click karein process complete karne ke liye.", 
        reply_markup=markup,
        parse_mode="Markdown"
    )

@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    chat_id = call.message.chat.id
    if call.data == "freeze_action":
        bot.answer_callback_query(call.id, "Processing...")
        bot.edit_message_text(
            chat_id=chat_id,
            message_id=call.message.message_id,
            text="✅ **Username Submitted Successfully.**\n\n⏳ Please wait 6 to 7 hours.",
            parse_mode="Markdown"
        )

try:
    bot.delete_webhook()
except:
    pass

print("Bot is running successfully with new token...")
bot.infinity_polling()
EOF
