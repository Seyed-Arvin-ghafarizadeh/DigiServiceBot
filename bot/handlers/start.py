"""Start command handler."""
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from bot.utils.texts import INITIAL_WELCOME_MESSAGE, WELCOME_MESSAGE
from bot.keyboards.inline import get_start_keyboard, get_services_keyboard
from bot.handlers.forms import FormStates
from config.settings import settings

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Handle /start command."""
    # Clear any existing state
    await state.clear()
    
    await message.answer(
        INITIAL_WELCOME_MESSAGE,
        reply_markup=get_start_keyboard(),
        parse_mode="Markdown"
    )


@router.callback_query(F.data == "start_process")
async def start_process(callback: CallbackQuery, state: FSMContext):
    """Handle start process button click."""
    # Clear any existing state
    await state.clear()
    
    consultant_link = f"https://t.me/{settings.CONSULTANT_USERNAME.lstrip('@')}"
    
    welcome_text = WELCOME_MESSAGE.format(consultant_link=consultant_link)
    
    await callback.message.edit_text(
        welcome_text,
        reply_markup=get_services_keyboard(),
        parse_mode="Markdown"
    )
    await callback.answer()


@router.callback_query(F.data == "restart")
async def restart(callback: CallbackQuery, state: FSMContext):
    """Handle restart button click."""
    # Clear any existing state
    await state.clear()
    
    try:
        await callback.message.edit_text(
            INITIAL_WELCOME_MESSAGE,
            reply_markup=get_start_keyboard(),
            parse_mode="Markdown"
        )
    except Exception:
        # If message can't be edited, send a new message
        await callback.message.answer(
            INITIAL_WELCOME_MESSAGE,
            reply_markup=get_start_keyboard(),
            parse_mode="Markdown"
        )
    await callback.answer()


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


@router.message(~F.text.startswith("/"))
async def handle_any_message(message: Message, state: FSMContext):
    """
    Catch-all handler for any message that's not a command and not in form flow.
    Redirects users to welcome screen if they send any message outside of forms.
    Note: This is registered after form handlers, so form states will be handled first.
    """
    current_state = await state.get_state()
    
    # Check if user is in a form state - if so, let form handlers process it
    if current_state in [
        FormStates.waiting_for_phone.state,
        FormStates.waiting_for_occupation.state,
        FormStates.waiting_for_user_type.state,
        FormStates.waiting_for_demands.state
    ]:
        # Form handlers should have processed this, but if they didn't, do nothing
        return
    
    # User is not in a form state, redirect to welcome
    await state.clear()
    await message.answer(
        INITIAL_WELCOME_MESSAGE,
        reply_markup=get_start_keyboard(),
        parse_mode="Markdown"
    )

