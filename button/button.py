import uuid
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder



def agree_btn():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="✅ Roziman", callback_data="agree")]
        ]
    )


def gender_btn():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="👨 Erkak", callback_data="male")],
            [InlineKeyboardButton(text="👩 Ayol", callback_data="female")]
        ]
    )


def meet_btn(user_id: int):
    kb = InlineKeyboardBuilder()

    kb.button(
        text="❤️ Like",
        callback_data=f"like_{user_id}"
    )
    kb.button(
        text="❌ Skip",
        callback_data=f"skip_{user_id}"
    )

    kb.adjust(2)
    return kb.as_markup()
