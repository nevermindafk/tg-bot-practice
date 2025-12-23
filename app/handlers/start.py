from aiogram import Router, types
from aiogram.filters import Command
from app import texts
router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    if message.from_user:
        txt=texts.start_msg(message.from_user)
        await message.answer(txt)