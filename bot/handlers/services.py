"""Service selection handlers."""
from aiogram import Router, F
from aiogram.types import CallbackQuery

from bot.utils.texts import SERVICE_DESCRIPTIONS
from bot.keyboards.inline import get_service_detail_keyboard, SERVICE_KEY_MAPPING

router = Router()


@router.callback_query(F.data.startswith("service_"))
async def show_service_detail(callback: CallbackQuery):
    """Show service description when user clicks on a service."""
    # Extract service key from callback data (e.g., "service_wordpress_website" -> "wordpress_website")
    service_key = callback.data.replace("service_", "")
    
    if service_key not in SERVICE_DESCRIPTIONS:
        await callback.answer("⚠️ خدمت مورد نظر یافت نشد.", show_alert=True)
        return
    
    description = SERVICE_DESCRIPTIONS[service_key]
    keyboard = get_service_detail_keyboard(service_key)
    
    await callback.message.edit_text(
        description,
        reply_markup=keyboard,
        parse_mode="Markdown"
    )
    await callback.answer()



