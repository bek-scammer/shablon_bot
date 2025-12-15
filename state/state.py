from aiogram.fsm.state import StatesGroup, State

class RegisterState(StatesGroup):
    rules = State()  
    photo = State()   
    name = State()   
    age = State()     
    gender = State()  
