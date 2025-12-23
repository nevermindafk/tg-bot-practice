from aiogram import Router, types
from aiogram.filters import Command
from app import texts
router = Router()

@router.message(Command("login"))
async def cmd_login(message: types.Message):
    if message.from_user:
        txt= texts.login_msg(message.from_user)
        await message.answer(txt)