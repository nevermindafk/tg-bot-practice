from aiogram import types

#Say_hello
def start_msg(usr: types.User) -> str:
    name= usr.first_name
    return(
        f"Привет <b>{name}</b>!\n"
        f"Рад тебя видеть!"   
    )
    
def login_msg(usr: types.User)-> str:
    name = usr.first_name
    return(
        f"заглушка для логина{name}"
    )