"""Main entry point for the Telegram bot."""
import asyncio
import logging
import sys
import platform
import os

from bot.bot import main

# Fix for Windows + VPN connectivity issues (only on Windows, not needed on Render)
# Windows ProactorEventLoop doesn't work well with some VPNs
# Switch to SelectorEventLoop for better compatibility
if platform.system() == 'Windows' and os.getenv('RENDER') is None:
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


if __name__ == "__main__":
    try:
        logger.info("Starting Telegram bot...")
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Error starting bot: {e}", exc_info=True)

