from aiogram import Router, types
from aiogram.filters import CommandStart
from bot.config import APP_NAME, MAX_FREE_GENERATIONS

router = Router(name="start")

@router.message(CommandStart())
async def cmd_start(message: types.Message):
    web_app_url = "https://clay-untributary-loise.ngrok-free.dev"  # Твоя ngrok-ссылка

    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[[
            types.KeyboardButton(
                text="Открыть ПостГений",
                web_app=types.WebAppInfo(url=web_app_url)
            )
        ]],
        resize_keyboard=True
    )

    await message.answer(
        f"👋 Привет! Я {APP_NAME}.\n\n"
        f"Загружай 2 фото + 3 ключевых слова — сгенерирую 5 готовых постов.\n"
        f"Тестовый режим (5 человек). У тебя {MAX_FREE_GENERATIONS} бесплатных генераций.",
        reply_markup=keyboard
    )