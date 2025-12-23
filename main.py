# libs
import asyncio
import sys
import logging
from aiogram import Dispatcher
# project imports
from bot import bot
from app.handlers import start, login

async def main():
    # logging
    logging.basicConfig(level=logging.INFO)
    # dispatcher
    dp = Dispatcher()
    
    # routers
    dp.include_routers(
     start.router,
     login.router   
    )
    
    # ANTISPAMBLOCK
    await bot.delete_webhook(drop_pending_updates=True)
    
    # start/log
    print("bot is running")
    await dp.start_polling(bot)

# entru
if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("bot stopped")
    
    
    