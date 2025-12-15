from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from database.database1 import get_random_user, add_skip
from button.button import meet_btn

router = Router()

async def show_profile(chat: Message, viewer_id: int):
    user = get_random_user(viewer_id)

    if not user:
        await chat.answer("❌ Hozircha boshqa foydalanuvchi qolmadi")
        return

    uid, name, age, photo = user

    await chat.answer_photo(
        photo=photo,
        caption=f"👤 {name}\n🎂 {age} yosh",
        reply_markup=meet_btn(uid)
    )



@router.callback_query(F.data.startswith("skip_"))
async def skip_user(call: CallbackQuery):
    skipped_user_id = int(call.data.split("_")[1])


    add_skip(
        from_user=call.from_user.id,
        to_user=skipped_user_id
    )


    await call.message.delete()

    await show_profile(call.message, call.from_user.id)
    await call.answer()
