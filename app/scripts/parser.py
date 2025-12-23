import aiohttp
import asyncio
import base64
import json
import aiofiles
import sys
from bs4 import BeautifulSoup
from config import UNI_LOGIN, UNI_PW, UNI_URL

class UniParser:
    def __init__(self):
        self.base_url = UNI_URL
        self.login = UNI_LOGIN
        self.password = UNI_PW
        self.session = None
    
    
    async def create_session(self):
        if not self.session:
            self.session = aiohttp.ClientSession()
            
    async def close_session(self):
        if self.session:
            await self.session.close()
            
    def get_auth_header(self):
        auth_str = f"{self.login}:{self.password}"
        b64_auth = base64.b64encode(auth_str.encode()).decode()
        return {"Authorization": f"Basic {b64_auth}"}
    
    async def get_schedule_html(self):
        await self.create_session()
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        headers.update(self.get_auth_header())
        
        try:
            endpoint = "https://www.do.ektu.kz/Protected/spa/DStudentBook_v2.asp"
            
            async with self.session.get(endpoint, headers=headers) as response:
                if response.status == 200:
                    html_text = await response.text()
                    return html_text
                else:
                    print(f"Ошибка доступа: {response.status}")
                    return None
        except Exception as ex:
            print(f"Ошибка соединения: {ex}")
            return None
        
    async def parse_schedule(self):
        html = await self.get_schedule_html()
        if not html:
            print("Ошибка: HTML пустой")
            return
        
        print("Успех! Первые 200 символов HTML:")
        print(html[:200]) 


if __name__ == "__main__":
    parser = UniParser()
    
    async def test():
        print("Начинаю тест парсера...")
        await parser.parse_schedule()
        await parser.close_session()
        print("Тест завершен.")

    # Фикс для винды
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
    asyncio.run(test())