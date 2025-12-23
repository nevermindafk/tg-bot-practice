from dotenv import load_dotenv
from os import getenv

load_dotenv()
TOKEN = getenv("TOKEN")
UNI_LOGIN=getenv("UNI_LOGIN")
UNI_PW=getenv("UNI_PW")
UNI_URL="https://www.do.ektu.kz/Protected/spa/DScheduleSemestr.asp"
if not all([TOKEN, UNI_LOGIN, UNI_PW, UNI_URL]):
    raise RuntimeError(".env is ont filled up")