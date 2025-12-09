"""Form handlers for collecting user data."""
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, CallbackQuery

from bot.utils.texts import (
    FORM_PHONE_PROMPT,
    FORM_OCCUPATION_PROMPT,
    FORM_USER_TYPE_PROMPT,
    FORM_DEMANDS_PROMPT,
    FORM_CONFIRMATION_MESSAGE,
    ERROR_INVALID_PHONE,
    ERROR_REQUIRED_FIELD,
    BUTTON_PERSON,
    BUTTON_ORGANIZATION
)
from bot.keyboards.inline import (
    get_user_type_keyboard, 
    get_back_to_services_keyboard, 
    get_form_step_keyboard,
    get_form_final_step_keyboard,
    SERVICE_KEY_MAPPING
)
from database.database import get_db_session
from database.repositories import UserRepository, ServiceRequestRepository
from database.models import UserType

router = Router()


class FormStates(StatesGroup):
    """FSM states for form collection."""
    waiting_for_phone = State()
    waiting_for_occupation = State()
    waiting_for_user_type = State()
    waiting_for_demands = State()


@router.callback_query(F.data.startswith("request_"))
async def start_request_form(callback: CallbackQuery, state: FSMContext):
    """Start the service request form."""
    service_key = callback.data.replace("request_", "")
    
    if service_key not in SERVICE_KEY_MAPPING:
        await callback.answer("⚠️ خدمت مورد نظر یافت نشد.", show_alert=True)
        return
    
    # Store service key in state
    await state.update_data(service_key=service_key)
    
    # Ask for phone number
    await callback.message.answer(
        FORM_PHONE_PROMPT,
        reply_markup=get_form_step_keyboard(),
        parse_mode="Markdown"
    )
    
    await state.set_state(FormStates.waiting_for_phone)
    await callback.answer()




@router.message(FormStates.waiting_for_phone)
async def process_phone(message: Message, state: FSMContext):
    """Process phone number input."""
    phone = message.text.strip()
    
    # Phone validation: must be exactly 11 numbers
    # Remove any non-digit characters for validation
    phone_digits = ''.join(filter(str.isdigit, phone))
    
    if not phone_digits or len(phone_digits) != 11:
        await message.answer(
            ERROR_INVALID_PHONE,
            reply_markup=get_form_step_keyboard()
        )
        return
    
    # Store phone number
    await state.update_data(phone_number=phone)
    
    # Ask for occupation
    await message.answer(
        FORM_OCCUPATION_PROMPT,
        reply_markup=get_form_step_keyboard(),
        parse_mode="Markdown"
    )
    
    await state.set_state(FormStates.waiting_for_occupation)


@router.message(FormStates.waiting_for_occupation)
async def process_occupation(message: Message, state: FSMContext):
    """Process occupation input."""
    occupation = message.text.strip()
    
    if not occupation:
        await message.answer(
            ERROR_REQUIRED_FIELD,
            reply_markup=get_form_step_keyboard()
        )
        return
    
    # Store occupation
    await state.update_data(occupation=occupation)
    
    # Ask for user type
    await message.answer(
        FORM_USER_TYPE_PROMPT,
        reply_markup=get_user_type_keyboard(),
        parse_mode="Markdown"
    )
    
    await state.set_state(FormStates.waiting_for_user_type)


@router.callback_query(FormStates.waiting_for_user_type, F.data.startswith("user_type_"))
async def process_user_type(callback: CallbackQuery, state: FSMContext):
    """Process user type selection."""
    user_type_str = callback.data.replace("user_type_", "")
    
    if user_type_str == "person":
        user_type = UserType.PERSON
    elif user_type_str == "organization":
        user_type = UserType.ORGANIZATION
    else:
        await callback.answer("⚠️ نوع کاربری نامعتبر است.", show_alert=True)
        return
    
    # Store user type
    await state.update_data(user_type=user_type)
    
    # Ask for demands
    await callback.message.answer(
        FORM_DEMANDS_PROMPT,
        reply_markup=get_form_final_step_keyboard(),
        parse_mode="Markdown"
    )
    
    await state.set_state(FormStates.waiting_for_demands)
    await callback.answer()


@router.callback_query(F.data == "form_next")
async def handle_form_next(callback: CallbackQuery, state: FSMContext):
    """Handle next button click in form steps."""
    current_state = await state.get_state()
    
    if current_state == FormStates.waiting_for_phone:
        # Skip phone, move to occupation
        await callback.message.answer(
            FORM_OCCUPATION_PROMPT,
            reply_markup=get_form_step_keyboard(),
            parse_mode="Markdown"
        )
        await state.set_state(FormStates.waiting_for_occupation)
        
    elif current_state == FormStates.waiting_for_occupation:
        # Skip occupation, move to user type
        await callback.message.answer(
            FORM_USER_TYPE_PROMPT,
            reply_markup=get_user_type_keyboard(),
            parse_mode="Markdown"
        )
        await state.set_state(FormStates.waiting_for_user_type)
        
    elif current_state == FormStates.waiting_for_user_type:
        # Can't skip user type selection, it's a choice
        await callback.answer("⚠️ لطفاً نوع کاربری خود را انتخاب کنید.", show_alert=True)
        return
    
    await callback.answer()


@router.message(FormStates.waiting_for_demands)
async def process_demands(message: Message, state: FSMContext):
    """Process demands input and save to database."""
    demands = message.text.strip()
    
    if not demands:
        await message.answer(
            ERROR_REQUIRED_FIELD,
            reply_markup=get_form_final_step_keyboard()
        )
        return
    
    # Get all form data
    data = await state.get_data()
    service_key = data.get("service_key")
    phone_number = data.get("phone_number")
    occupation = data.get("occupation")
    user_type = data.get("user_type")
    
    # Get service name
    service_name = SERVICE_KEY_MAPPING.get(service_key, service_key)
    
    # Get service description
    from bot.utils.texts import SERVICE_DESCRIPTIONS
    service_description = SERVICE_DESCRIPTIONS.get(service_key, "")
    
    # Save to database
    try:
        with get_db_session() as db:
            # Get or create user
            user = UserRepository.get_by_telegram_id(db, message.from_user.id)
            
            if not user:
                username = message.from_user.username or None
                user = UserRepository.create(
                    db,
                    telegram_id=message.from_user.id,
                    username=username
                )
            
            # Update user info (handle None values for skipped fields)
            UserRepository.update(
                db,
                user,
                phone_number=phone_number or None,
                occupation=occupation or None,
                user_type=user_type
            )
            
            # Create service request
            ServiceRequestRepository.create(
                db,
                user_id=user.id,
                service_name=service_name,
                demands=demands,
                description=service_description
            )
        
        # Send confirmation message
        await message.answer(
            FORM_CONFIRMATION_MESSAGE,
            reply_markup=get_back_to_services_keyboard(),
            parse_mode="Markdown"
        )
        
        # Clear state
        await state.clear()
        
    except Exception as e:
        await message.answer(
            "❌ متأسفانه خطایی رخ داد. لطفاً دوباره تلاش کنید.",
            reply_markup=get_back_to_services_keyboard()
        )
        await state.clear()
        # In production, log the error
        print(f"Error saving request: {e}")

