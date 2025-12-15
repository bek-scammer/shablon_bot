from aiogram import Router, F
from aiogram.types import CallbackQuery

from database.database1 import add_like, is_match, get_username
from handler.user.meet import show_profile

router = Router()


@router.callback_query(F.data.startswith("like_"))
async def like_user(call: CallbackQuery):
    liked_user_id = int(call.data.split("_")[1])
    from_user_id = call.from_user.id


    add_like(from_user_id, liked_user_id)

    
    if is_match(from_user_id, liked_user_id):
        username1 = get_username(from_user_id)
        username2 = get_username(liked_user_id)

        
        username1 = f"tg://user?id={from_user_id}" if not username1 else f"@{username1}"
        username2 = f"tg://user?id={liked_user_id}" if not username2 else f"@{username2}"

        
        await call.bot.send_message(
            from_user_id,
            f"💞 MATCH!\nSizga mos keldi: {username2}"
        )

        await call.bot.send_message(
            liked_user_id,
            f"💞 MATCH!\nSizga mos keldi: {username1}"
        )

    await call.message.delete()
    await show_profile(call.message, from_user_id)
    await call.answer("❤️ Like qilindi")
