from aiogram import Router
from aiogram.types import Message
from button.button import agree_btn
from aiogram.filters import CommandStart

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "📄 Bot qoidalari:\nBu botga o'z xoxishingiz bilan kiring\nbiz hech narsaga javob bermaymiz❌\nbotdan faqat 18 yoshdan o'tganlar foydalanishi mumkin✅",
        reply_markup=agree_btn()   # 👈 MUHIM
    )
