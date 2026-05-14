import os
from telethon.sync import TelegramClient

api_id = 22326447
api_hash = 'ff5fdd6ad8e37428cc3283103f9cabac'
session_name = 'session_380997122519'
file_name = f"{session_name}.session"

print(f"Рабочая директория: {os.getcwd()}")
print(f"Файл {file_name} существует физически? {os.path.exists(file_name)}")

client = TelegramClient(session_name, api_id, api_hash)
client.connect()
print(f"Статус авторизации на сервере: {client.is_user_authorized()}")
client.disconnect()