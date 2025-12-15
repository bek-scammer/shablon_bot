from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config.token1 import bot_token

bot = Bot(bot_token)
dp = Dispatcher(storage=MemoryStorage())
