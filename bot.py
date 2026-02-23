import telebot

TOKEN = "8720346249:AAFKv4Nix_XZ1SLHrPSjb8T5dwRsi2eplj4"
ADMIN_ID = 1318494699  # 1318494699

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "👋 KYC শুরু করতে আপনার পূর্ণ নাম লিখুন।")

@bot.message_handler(func=lambda message: True)
def handle_all(message):
    user_info = f"""
📩 নতুন KYC মেসেজ

👤 নাম: {message.from_user.first_name}
🆔 ID: {message.from_user.id}
📎 Username: @{message.from_user.username}

✉️ মেসেজ:
{message.text}
"""
    bot.send_message(ADMIN_ID, user_info)
    bot.reply_to(message, "✅ আপনার তথ্য গ্রহণ করা হয়েছে। ধন্যবাদ।")

bot.infinity_polling()
