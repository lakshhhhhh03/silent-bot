from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters
import uuid

BOT_TOKEN = "8960537375:AAFW5GK-sBk-I5LBdk5WanoE-4vyyslO3Js"
OWNER_1 = 5917914615
OWNER_2 = 8726590812

ADMINS = [OWNER_1, OWNER_2]
QR_IMAGE = "qr.Jpg"
APK_FILE = "SuperPhonePE.apk"

WELCOME = """🔥 Welcome To Super Phone PE 🔥

🚀 India ka Premium Android Experience aapka intezar kar raha hai.

⚡ Fast Performance
🔐 Premium Features
🛡️ Secure Access
💎 Exclusive Version

Kya aap Super Phone PE lene ke liye ready hain? 😎"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    kb=[[InlineKeyboardButton("✅ Yes",callback_data="yes"),InlineKeyboardButton("❌ No",callback_data="no")]]
    await update.message.reply_text(WELCOME,reply_markup=InlineKeyboardMarkup(kb))

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q=update.callback_query
    await q.answer()
    if q.data=="no":
        await q.message.reply_text("Jab ready ho wapas aa jana.")
    elif q.data=="yes":
        kb=[[InlineKeyboardButton("✅ I Paid",callback_data="paid")]]
        with open(QR_IMAGE,"rb") as f:
            await q.message.reply_photo(photo=f,caption="💰 Payment Amount: ₹500",reply_markup=InlineKeyboardMarkup(kb))
    elif q.data=="paid":
        context.user_data["step"]="utr"
        await q.message.reply_text("📥 Apna UTR Number bhejiye.")
    elif q.data.startswith("approve_"):
        uid=int(q.data.split("_")[1])
        key=str(uuid.uuid4()).split("-")[0].upper()
        await context.bot.send_message(uid,f"🎉 Approved\n\nLicense Key: {key}")
        with open(APK_FILE,"rb") as f:
            await context.bot.send_document(uid,document=f)
        await q.edit_message_caption(caption="✅ Payment Approved")
    elif q.data.startswith("reject_"):
        uid=int(q.data.split("_")[1])
        await context.bot.send_message(uid,"❌ Payment rejected.")
        await q.edit_message_caption(caption="❌ Payment Rejected")

async def messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get("step")=="utr":
        context.user_data["utr"]=update.message.text
        context.user_data["step"]="photo"
        await update.message.reply_text("📷 Screenshot upload kijiye.")
    elif context.user_data.get("step")=="photo":
        if not update.message.photo:
            await update.message.reply_text("Photo bhejiye.")
            return
        photo = update.message.photo[-1].file_id
u = update.effective_user

kb = InlineKeyboardMarkup([[
    InlineKeyboardButton("✅ APPROVE", callback_data=f"approve_{u.id}"),
    InlineKeyboardButton("❌ REJECT", callback_data=f"reject_{u.id}")
]])

cap = f"Name: {u.full_name}\nID: {u.id}\nUsername: @{u.username}\nUTR: {context.user_data['utr']}"

for admin in ADMINS:
    await context.bot.send_photo(
        chat_id=admin,
        photo=photo,
        caption=cap,
        reply_markup=kb
    )

await update.message.reply_text("Verification ka wait karein.")
context.user_data.clear()

app=Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start",start))
app.add_handler(CallbackQueryHandler(buttons))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,messages))
app.add_handler(MessageHandler(filters.PHOTO,messages))
print("Bot Running...")
app.run_polling()
