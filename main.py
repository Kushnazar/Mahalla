import telebot
from telebot import types

TOKEN = "8900235769:AAFaXFI_pFD0n3w2PhyAEJbqBFtaAoWGcx8"
bot = telebot.TeleBot(TOKEN)

MAXFIY_PAROL = "MFY3436"
foydalanuvchilar_holati = {}

FUQAROLAR_BAZASI = [
    {
        "fish": "Yusupov Alisher Baxtiyor o'g'li",
        "pasport": "AD1234567",
        "tugilgan_yil": "1998",
        "manzil": "Hazorasp tumani, Navro'z MFY",
        "telefon": "+998 90 123-45-67",
    },
    {
        "fish": "Karimov Anvar Sobirovich",
        "pasport": "AC7654321",
        "tugilgan_yil": "1985",
        "manzil": "Hazorasp tumani, O'zbekiston MFY",
        "telefon": "+998 91 987-65-43",
    },
]


@bot.message_handler(commands=["start"])
def send_welcome(message):
  user_id = message.from_user.id
  foydalanuvchilar_holati[user_id] = False
  tozalash = types.ReplyKeyboardRemove()
  bot.send_message(
      message.chat.id,
      "🔒 Assalomu alaykum! Mahalla botiga xush kelibsiz.\nBotdan foydalanish"
      " uchun **maxfiy parolni** kiriting:",
      reply_markup=tozalash,
  )


@bot.message_handler(func=lambda message: True)
def handle_message(message):
  user_id = message.from_user.id
  matn = message.text.strip()

  if foydalanuvchilar_holati.get(user_id, False) == False:
    if matn == MAXFIY_PAROL:
      foydalanuvchilar_holati[user_id] = True
      markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
      btn = types.KeyboardButton("🏡 Mahalla xizmatlari")
      markup.add(btn)
      bot.send_message(
          message.chat.id,
          "✅ Parol to'g'ri! Kerakli tugmani bosing:",
          reply_markup=markup,
      )
    else:
      bot.send_message(message.chat.id, "❌ Parol noto'g'ri! Qaytadan kiriting:")
    return

  if matn == "🏡 Mahalla xizmatlari":
    bot.send_message(
        message.chat.id,
        "🔍 Qidirish uchun **F.I.Sh** yoki **Pasport** seriyasini yuboring:",
        parse_mode="Markdown",
    )
    return

  qidiruv = matn.lower()
  topilganlar = [
      odam
      for odam in FUQAROLAR_BAZASI
      if qidiruv in odam["fish"].lower() or qidiruv in odam["pasport"].lower()
  ]

  if topilganlar:
    javob = "📋 **Qidiruv natijasi:**\n\n"
    for o in topilganlar:
      javob += (
          f"👤 **F.I.Sh:** {o['fish']}\n🆔 **Pasport:** {o['pasport']}\n📅"
          f" **Tug'ilgan yil:** {o['tugilgan_yil']}\n🏠 **Manzil:**"
          f" {o['manzil']}\n📞 **Telefon:** {o['telefon']}\n------------------------\n"
      )
    bot.send_message(message.chat.id, javob, parse_mode="Markdown")
  else:
    bot.send_message(
        message.chat.id, "⚠️ Bunday ma'lumotga ega fuqaro topilmadi."
    )


bot.infinity_polling()
