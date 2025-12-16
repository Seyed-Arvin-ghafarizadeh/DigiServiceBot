"""Bot instance and setup."""
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.fsm.storage.memory import MemoryStorage
from aiohttp import ClientSession, ClientTimeout
from aiohttp.hdrs import USER_AGENT
from aiohttp.http import SERVER_SOFTWARE
from aiogram.__meta__ import __version__

from config.settings import settings
from bot.handlers import start, services, forms

logger = logging.getLogger(__name__)


class CustomAiohttpSession(AiohttpSession):
    """Custom session with extended timeouts for better connectivity."""
    
    async def create_session(self) -> ClientSession:
        """Create aiohttp session with custom timeout configuration."""
        if self._should_reset_connector:
            await self.close()

        if self._session is None or self._session.closed:
            # Create connector with custom settings
            connector = self._connector_type(**self._connector_init)
            
            # Create session with extended timeout
            timeout = ClientTimeout(
                total=60,  # Total timeout: 60 seconds
                connect=30,  # Connection timeout: 30 seconds
                sock_read=30,  # Socket read timeout: 30 seconds
            )
            
            self._session = ClientSession(
                connector=connector,
                timeout=timeout,
                headers={
                    USER_AGENT: f"{SERVER_SOFTWARE} aiogram/{__version__}",
                },
            )
            self._should_reset_connector = False

        return self._session


# Configure session with longer timeouts and optional proxy
session = CustomAiohttpSession(
    proxy=settings.PROXY_URL if settings.PROXY_URL else None
)

# Initialize bot and dispatcher with custom session
bot = Bot(token=settings.BOT_TOKEN, session=session)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


def register_handlers():
    """Register all bot handlers."""
    # Register form handlers first (higher priority for form states)
    dp.include_router(forms.router)
    # Register services handler
    dp.include_router(services.router)
    # Register start handler last (catch-all for non-form messages)
    dp.include_router(start.router)


async def main():
    """Main function to start the bot."""
    # Register handlers
    register_handlers()
    
    # Initialize database
    from database.database import init_db
    init_db()
    
    # Test connection before starting polling
    try:
        logger.info("Testing connection to Telegram API...")
        me = await bot.get_me()
        logger.info(f"Successfully connected! Bot: @{me.username} (ID: {me.id})")
    except Exception as e:
        logger.error(f"Failed to connect to Telegram API: {e}")
        logger.error("Please check:")
        logger.error("1. Your internet connection")
        logger.error("2. BOT_TOKEN environment variable is set correctly")
        logger.error("3. Firewall/proxy settings")
        logger.error("4. Telegram API is accessible from your network")
        logger.error("5. If using proxy, verify PROXY_URL is correct")
        raise
    
    # Start polling with retry on errors
    try:
        logger.info("Starting polling...")
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    except Exception as e:
        logger.error(f"Error during polling: {e}", exc_info=True)
        raise
    finally:
        await bot.session.close()

