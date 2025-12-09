"""Professional inline keyboards for the bot."""
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from typing import Dict


def get_start_keyboard() -> InlineKeyboardMarkup:
    """
    Create initial start button keyboard.
    """
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🚀 شروع", callback_data="start_process")
        ]
    ])
    return keyboard


def get_services_keyboard() -> InlineKeyboardMarkup:
    """
    Create main services keyboard with professional glass-effect design.
    Uses emojis and organized layout for visual appeal.
    Includes restart button.
    """
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🌐 وب‌سایت وردپرس", callback_data="service_wordpress_website"),
            InlineKeyboardButton(text="💻 اپلیکیشن وب", callback_data="service_web_applications")
        ],
        [
            InlineKeyboardButton(text="🤖 ربات تلگرام", callback_data="service_telegram_bots"),
            InlineKeyboardButton(text="🧠 ربات هوشمند", callback_data="service_smart_telegram_bots")
        ],
        [
            InlineKeyboardButton(text="🔌 افزونه وردپرس", callback_data="service_wordpress_plugins"),
            InlineKeyboardButton(text="📈 پکیج سئو", callback_data="service_seo_packages")
        ],
        [
            InlineKeyboardButton(text="📢 تبلیغات گوگل", callback_data="service_google_ads"),
            InlineKeyboardButton(text="🎨 طراحی لوگو", callback_data="service_logo_design")
        ],
        [
            InlineKeyboardButton(text="✍️ تولید محتوا", callback_data="service_content_creation"),
            InlineKeyboardButton(text="📱 بازاریابی اجتماعی", callback_data="service_social_marketing")
        ],
        [
            InlineKeyboardButton(text="🔄 شروع مجدد", callback_data="restart")
        ]
    ])
    return keyboard


def get_service_detail_keyboard(service_key: str) -> InlineKeyboardMarkup:
    """
    Create keyboard for service detail page with back button and restart button.
    """
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="📤 ارسال درخواست", callback_data=f"request_{service_key}")
        ],
        [
            InlineKeyboardButton(text="🔙 بازگشت به خدمات", callback_data="back_to_services")
        ],
        [
            InlineKeyboardButton(text="🔄 شروع مجدد", callback_data="restart")
        ]
    ])
    return keyboard


def get_user_type_keyboard() -> InlineKeyboardMarkup:
    """
    Create keyboard for user type selection with restart button.
    """
    from bot.utils.texts import BUTTON_RESTART
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="👤 شخص حقیقی", callback_data="user_type_person"),
            InlineKeyboardButton(text="🏢 سازمان / شرکت", callback_data="user_type_organization")
        ],
        [
            InlineKeyboardButton(text=BUTTON_RESTART, callback_data="restart")
        ]
    ])
    return keyboard


def get_back_to_services_keyboard() -> InlineKeyboardMarkup:
    """
    Create simple back to services keyboard with restart button.
    """
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🔙 بازگشت به خدمات", callback_data="back_to_services")
        ],
        [
            InlineKeyboardButton(text="🔄 شروع مجدد", callback_data="restart")
        ]
    ])
    return keyboard


def get_form_step_keyboard() -> InlineKeyboardMarkup:
    """
    Create keyboard for form steps with restart button only.
    """
    from bot.utils.texts import BUTTON_RESTART
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=BUTTON_RESTART, callback_data="restart")
        ]
    ])
    return keyboard


def get_form_final_step_keyboard() -> InlineKeyboardMarkup:
    """
    Create keyboard for final form step with restart button only.
    """
    from bot.utils.texts import BUTTON_RESTART
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text=BUTTON_RESTART, callback_data="restart")
        ]
    ])
    return keyboard


# Service key mapping for callback data to service names
SERVICE_KEY_MAPPING: Dict[str, str] = {
    "wordpress_website": "وب‌سایت وردپرس",
    "web_applications": "اپلیکیشن‌های وب",
    "telegram_bots": "ربات‌های تلگرام",
    "smart_telegram_bots": "ربات‌های هوشمند تلگرام",
    "wordpress_plugins": "افزونه‌های سفارشی وردپرس",
    "seo_packages": "پکیج‌های سئو",
    "google_ads": "تبلیغات گوگل",
    "logo_design": "طراحی لوگو",
    "content_creation": "تولید محتوا",
    "social_marketing": "بازاریابی اجتماعی و برندینگ"
}

