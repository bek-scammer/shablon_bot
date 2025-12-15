from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from state.state import RegisterState
from button.button import gender_btn, meet_btn
from database.database1 import add_user
from handler.user.meet import show_profile

router = Router()



@router.callback_query(F.data == "agree")
async def agree(call: CallbackQuery, state: FSMContext):
    await call.message.answer("📸 Rasm yuboring (majburiy)")
    await state.set_state(RegisterState.photo)
    await call.answer()



@router.message(RegisterState.photo)
async def photo(msg: Message, state: FSMContext):
    if not msg.photo:
        await msg.answer("❌ Rasm majburiy")
        return

    await state.update_data(photo=msg.photo[-1].file_id)
    await msg.answer("👤 Ismingizni kiriting")
    await state.set_state(RegisterState.name)



@router.message(RegisterState.name)
async def name(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await msg.answer("🎂 Yoshingizni kiriting")
    await state.set_state(RegisterState.age)



@router.message(RegisterState.age)
async def age(msg: Message, state: FSMContext):
    if not msg.text.isdigit():
        await msg.answer("❌ Yoshingiz raqam bo‘lsin")
        return

    await state.update_data(age=int(msg.text))
    await msg.answer(
        "🚻 Siz erkakmisiz yoki ayol?",
        reply_markup=gender_btn()
    )
    await state.set_state(RegisterState.gender)



@router.callback_query(
    RegisterState.gender,
    F.data.in_(["male", "female"])
)
async def gender(call: CallbackQuery, state: FSMContext):
    await state.update_data(gender=call.data)
    data = await state.get_data()

    add_user(
        user_id=call.from_user.id,
        username=call.from_user.username,
        name=data["name"],
        age=data["age"],
        gender=data["gender"],
        photo=data["photo"]
    )

    

    await state.clear()
    await show_profile(call.message, call.from_user.id)
    await call.answer()
