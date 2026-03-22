import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# Включим логирование
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- ЗАМЕНИТЕ 'YOUR_TOKEN' НА ВАШ РЕАЛЬНЫЙ ТОКЕН! ---
TOKEN = '8259665835:AAH2tgiblPwB1sXdUeSpQKHpj6FDkr5qZ7k'

# Базовая фраза для добавления в каждую аннотацию
CALL_TO_ACTION = "\n\nНажми на \"перейти на сайт\"⤵️, чтобы узнать подробности."

# Словарь с данными для каждой кнопки
# Ключ - callback_data, значение - (текст_аннотации, url)
BUTTONS_DATA = {
    # ... (все предыдущие кнопки остаются без изменений) ...
    'search_tour': (
        "🔍 Поиск тура\n"
        "Поиск и бронирование стандартного тура." + CALL_TO_ACTION,
        "https://agency.pegast.ru/PackageSearch"
    ),
    'hotel': (
        "🏨 Поиск отеля\n"
        "Бронирование отелей, санаториев, турбаз в России и за рубежом." + CALL_TO_ACTION,
        "https://agency.pegast.ru/HotelSearch"
    ),
    'flight': (
        "🛫 Поиск авиабилета\n"
        "Поиск и бронирование авиабилетов по направлениям туроператора." + CALL_TO_ACTION,
        "https://agency.pegast.ru/FlightSearch"
    ),
    'create_tour': (
        "✈️ Конструктор тура\n"
        "Создание нестандартного тура." + CALL_TO_ACTION,
        "https://agency.pegast.ru/DynamicBooking"
    ),
    'payment': (
        "💰 Условия оплаты\n"
        "Условия оплаты зависят от типа тура и количества дней до вылета." + CALL_TO_ACTION,
        "https://agency.pegast.ru/bill_payment"
    ),
    'bonus': (
        "🎁 Бонусная программа\n"
        "Для участия в бонусной программе каждому пользователю необходимо иметь персональный логин. "
        "Бонусы начисляются только при бронировании туров, отмеченных в поиске розовой иконкой Sales & Smiles Plus." + CALL_TO_ACTION,
        "https://agency.pegast.ru/bonuses-and-discounts"
    ),
    'webinar': (
        "📺 Вебинары\n"
        "Онлайн-семинары в режиме реального времени. Запись вебинаров сохраняются в разделе \"Архив онлайн-семинаров\"." + CALL_TO_ACTION,
        "https://agency.pegast.ru/webinars"
    ),
    'infotour': (
        "🧳 Рекламные туры\n"
        "Для участия в инфотурах пользователю необходимо иметь персональный логин в системе бронирования туроператора." + CALL_TO_ACTION,
        "https://agency.pegast.ru/famtrips/list"
    ),
    'newsletter': (
        "📧 Подписка на рассылку\n"
        "Подпишитесь на email-рассылку, чтобы быть в курсе выгодных предложений." + CALL_TO_ACTION,
        "https://agency.pegast.ru/podpiska_na_rassilku"
    ),
    'news': (
        "📰 Новости\n"
        "Федеральные и региональные новости туроператора." + CALL_TO_ACTION,
        "https://agency.pegast.ru/news?f"
    ),
    # --- НОВЫЕ КНОПКИ ---
    'create_login': (
        "🔑 Создать логин\n"
        "Для создания нового логина необходимо пройти идентификацию на сайте. Для этого пройдите по ссылке под любым логином агентства https://pegast.ru/agency/private/employee/cooperation_form. Во вкладке «Идентификация пользователя» введите данные нового менеджера. Ниже отметьте «Это не мой персональный логин». После этого в течение 1-2 рабочих дней на указанный эл. адрес поступит письмо с логином, паролем и бонусным счетом сотрудника." + CALL_TO_ACTION,
        "https://pegast.ru/agency/private/employee/cooperation_form"
    ),
    'contacts': (
        "📞 Контакты\n"
        "Для просмотра контактов офиса туроператора выберите ваш город в шапке сайта." + CALL_TO_ACTION,
        "https://agency.pegast.ru/about-company/contacts"
    )
}


def get_compact_keyboard():
    """
    Возвращает компактную клавиатуру с кнопками в 2 столбца.
    Включает 12 кнопок (6 рядов).
    """
    keyboard = [
        [
            InlineKeyboardButton("🔍 Поиск тура", callback_data='search_tour'),
            InlineKeyboardButton("🏨 Поиск отеля", callback_data='hotel')
        ],
        [
            InlineKeyboardButton("🛫 Поиск авиабилета", callback_data='flight'),
            InlineKeyboardButton("✈️ Конструктор", callback_data='create_tour')
        ],
        [
            InlineKeyboardButton("💰 Оплата", callback_data='payment'),
            InlineKeyboardButton("🎁 Бонусы", callback_data='bonus')
        ],
        [
            InlineKeyboardButton("📺 Вебинары", callback_data='webinar'),
            InlineKeyboardButton("🧳 Инфотуры", callback_data='infotour')
        ],
        [
            InlineKeyboardButton("📧 Рассылка", callback_data='newsletter'),
            InlineKeyboardButton("📰 Новости", callback_data='news')
        ],
        # --- НОВЫЙ РЯД С ДВУМЯ КНОПКАМИ ---
        [
            InlineKeyboardButton("🔑 Создать логин", callback_data='create_login'),
            InlineKeyboardButton("📞 Контакты", callback_data='contacts')
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


def get_menu_with_site_button(url):
    """
    Возвращает клавиатуру с кнопкой перехода на сайт и компактным меню (12 кнопок).
    """
    keyboard = [
        [InlineKeyboardButton("🔗 Перейти на сайт", url=url)],
        [
            InlineKeyboardButton("🔍 Поиск тура", callback_data='search_tour'),
            InlineKeyboardButton("🏨 Поиск отеля", callback_data='hotel')
        ],
        [
            InlineKeyboardButton("🛫 Поиск авиабилета", callback_data='flight'),
            InlineKeyboardButton("✈️ Конструктор", callback_data='create_tour')
        ],
        [
            InlineKeyboardButton("💰 Оплата", callback_data='payment'),
            InlineKeyboardButton("🎁 Бонусы", callback_data='bonus')
        ],
        [
            InlineKeyboardButton("📺 Вебинары", callback_data='webinar'),
            InlineKeyboardButton("🧳 Инфотуры", callback_data='infotour')
        ],
        [
            InlineKeyboardButton("📧 Рассылка", callback_data='newsletter'),
            InlineKeyboardButton("📰 Новости", callback_data='news')
        ],
        [
            InlineKeyboardButton("🔑 Создать логин", callback_data='create_login'),
            InlineKeyboardButton("📞 Контакты", callback_data='contacts')
        ]
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Отправляет приветственное сообщение и компактное меню"""
    user = update.effective_user
    welcome_message = (
        f"👋 Привет, {user.first_name or 'коллега'}!\n"
        f"Я бот-помощник турагента PEGAS Touristik.\n\n"
        f"👇 Выбери нужный раздел:"
    )

    await update.message.reply_text(
        welcome_message,
        reply_markup=get_compact_keyboard(),
        disable_web_page_preview=True
    )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обрабатывает нажатия на инлайн-кнопки"""
    query = update.callback_query
    await query.answer()

    button_key = query.data

    if button_key in BUTTONS_DATA:
        annotation, url = BUTTONS_DATA[button_key]

        # Отправляем НОВОЕ сообщение с аннотацией и полным компактным меню
        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text=annotation,
            reply_markup=get_menu_with_site_button(url)
        )


def main() -> None:
    """Запускает бота"""
    application = Application.builder().token(TOKEN).build()

    # Регистрируем обработчики
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_handler))

    print("🚀 Бот успешно запущен с обновленным меню!")
    print("📌 Компактное меню в 2 столбца:")
    print("   • 12 кнопок в 6 рядах")
    print("   • Добавлены кнопки '🔑 Создать логин' и '📞 Контакты'")

    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == '__main__':
    main()