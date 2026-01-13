from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🏫 IT Live haqida")],
        [
            KeyboardButton(text="📚 Kurslar"),
            KeyboardButton(text="🧑‍🏫 Mentorlar")
        ],
        [
            KeyboardButton(text="📞 Biz bilan bog‘lanish",request_contact=True),
            KeyboardButton(text="📍 Lokatsiyamiz")
        ]
    ],
    resize_keyboard=True
)
kurslar = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🤖 Robotexniika")],
        [
            KeyboardButton(text="Foundation"),
            KeyboardButton(text="Frontend")
        ],
        [
            KeyboardButton(text="Backend"),
            KeyboardButton(text="Buxgalteria")
        ],
        [
            KeyboardButton(text="🔙 Orqaga")
        ]
    ],
    resize_keyboard=True
)






