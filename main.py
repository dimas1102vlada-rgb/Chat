import asyncio
import configparser
import time
from pyrogram import Client

# --- НАСТРОЙКИ ИЗ КОНФИГА ---
config = configparser.ConfigParser()
config.read("config.ini")

try:
    API_ID = config.getint("Telegram", "api_id")
    API_HASH = config.get("Telegram", "api_hash")
    CHANNEL_ID = config.get("Telegram", "channel_id")
except Exception as e:
    print(f"❌ Ошибка чтения конфига: {e}")
    exit()

# --- КОНСТАНТЫ ---
SAVED_MESSAGES_ID = "me"
CHECK_INTERVAL = 60 # Интервал между повторами в секундах

async def main():
    app = Client("repeater_session", api_id=API_ID, api_hash=API_HASH)
    await app.start()
    print("🟢 Скрипт запущен. Ожидаю первое сообщение в Избранном...")

    message_to_repeat = None # Здесь будет храниться объект сообщения для повтора

    try:
        # --- ЭТАП 1: Ждем, пока пользователь пришлет сообщение ---
        while message_to_repeat is None:
            # Проверяем новые сообщения
            messages = await app.get_chat_history(SAVED_MESSAGES_ID, limit=1)
            latest_msg = messages[0]

            # Если есть новое сообщение и мы еще ничего не сохраняли
            if latest_msg.message_id:
                print("✅ Сообщение получено. Начинаю повторную публикацию...")
                message_to_repeat = latest_msg
                # Ставим реакцию, чтобы пометить начало работы
                await app.reactions.add(SAVED_MESSAGES_ID, latest_msg.message_id, "🔁")

            await asyncio.sleep(5) # Проверяем наличие нового сообщения каждые 5 секунд

        # --- ЭТАП 2: Бесконечный цикл повтора ---
        print(f"🔁 Теперь сообщение будет отправляться в чат каждые {CHECK_INTERVAL} секунд.")
        while True:
            # Отправляем сохраненное сообщение
            await app.forward_messages(
                chat_id=CHANNEL_ID,
                from_chat_id=SAVED_MESSAGES_ID,
                message_ids=message_to_repeat.message_id
            )
            current_time = time.strftime("%H:%M:%S")
            print(f"📢 Сообщение отправлено повторно. Время: {current_time}")

            # Пауза перед следующим повтором
            await asyncio.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\n⏹️ Скрипт остановлен вручную.")
    finally:
        await app.stop()
        print("🔌 Сессия закрыта.")

if __name__ == "__main__":
    asyncio.run(main())
