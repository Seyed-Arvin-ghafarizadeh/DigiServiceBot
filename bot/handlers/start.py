"""Start command handler."""
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from bot.utils.texts import WELCOME_MESSAGE
from bot.keyboards.inline import get_services_keyboard
from config.settings import settings

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Handle /start command."""
    # Clear any existing state
    await state.clear()
    
    consultant_link = f"https://t.me/{settings.CONSULTANT_USERNAME.lstrip('@')}"
    
    welcome_text = WELCOME_MESSAGE.format(consultant_link=consultant_link)
    
    await message.answer(
        welcome_text,
        reply_markup=get_services_keyboard(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "back_to_services")
async def back_to_services(callback: CallbackQuery, state: FSMContext):
    """Handle back to services button."""
    # Clear any existing form state
    await state.clear()
    
    consultant_link = f"https://t.me/{settings.CONSULTANT_USERNAME.lstrip('@')}"
    
    welcome_text = WELCOME_MESSAGE.format(consultant_link=consultant_link)
    
    await callback.message.edit_text(
        welcome_text,
        reply_markup=get_services_keyboard(),
        parse_mode="Markdown"
    )
    await callback.answer()

