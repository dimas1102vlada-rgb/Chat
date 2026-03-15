import asyncio
from pyrogram import Client

# --- НАСТРОЙКИ ---
API_ID = 1234567        # Вставь свой App ID
API_HASH = "your_api_hash" # Вставь свой API Hash
PHONE_NUMBER = "+79001112233" # Твой номер телефона в международном формате

# --- КОД ---
async def main():
    # Создаем экземпляр клиента, используя номер телефона
    app = Client("my_session", api_id=API_ID, api_hash=API_HASH)

    await app.start()
    print("Бот запущен. Авторизация...")

    # Проверяем, авторизован ли пользователь
    user = await app.get_me()
    print(f'Привет, {user.first_name}!')

    # Данные для отправки
    chat_id = "@твой_канал" # Или ID чата, например -100123456789
    message_text = "Привет всем! Это сообщение отправлено через скрипт."

    # Отправка сообщения
    await app.send_message(chat_id, message_text)
    print("✅ Сообщение успешно отправлено!")

    await app.stop()

if __name__ == "__main__":
    asyncio.run(main())
