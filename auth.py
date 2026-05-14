from telethon.sync import TelegramClient

# Вставь данные от нового аккаунта
api_id = 22326447
api_hash = 'ff5fdd6ad8e37428cc3283103f9cabac'
phone = '+380997122519'     # Обязательно с плюсом

print("Подключаемся к Telegram...")
# Создаем новую чистую сессию
with TelegramClient('session_380997122519', api_id, api_hash) as client:
    client.send_message('me', 'Авторизация прошла успешно!')
    print("Файл сессии session_380997122519.session успешно создан!")