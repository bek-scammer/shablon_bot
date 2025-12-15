import asyncio
from loader.loader1 import dp, bot
from handler.user import user, register, meet, like
from database.database1 import init_db

dp.include_router(user.router)
dp.include_router(register.router)
dp.include_router(meet.router)
dp.include_router(like.router)

async def main():  
    init_db()                                                                                                                         
    await dp.start_polling(bot)

asyncio.run(main())
print("tugadi")