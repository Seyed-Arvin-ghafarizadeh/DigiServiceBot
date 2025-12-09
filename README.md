# Telegram Digital Service Provider Bot

A professional Telegram bot for selling digital services with database integration and REST API endpoints.

## Features

- 10 digital services (WordPress, Web Apps, Telegram Bots, SEO, etc.)
- User data collection and storage
- Professional Persian UI with glass-effect buttons
- FastAPI REST endpoints for data access
- SQLAlchemy database with repository pattern
- Modular OOP architecture

## Tech Stack Recommendations

### Why These Technologies?

**Telegram Bot Library: aiogram 3.x**
- Modern async-first framework
- Excellent FSM (Finite State Machine) support for form handling
- Active development and community support
- Built-in support for inline keyboards and callbacks
- Perfect for Persian/RTL text handling

**API Framework: FastAPI**
- Modern, fast, async framework
- Automatic API documentation (Swagger/OpenAPI)
- Type hints and Pydantic validation
- Easy to integrate with SQLAlchemy
- Perfect for future frontend integration

**Database: SQLAlchemy**
- Industry-standard ORM
- Easy to switch between SQLite (development) and PostgreSQL (production)
- Repository pattern for clean data access
- Type-safe queries

**Why This Stack Works Best:**
1. **All async/await compatible** - aiogram, FastAPI, and SQLAlchemy all support async operations
2. **Type safety** - Pydantic schemas and SQLAlchemy models provide type checking
3. **Scalability** - Easy to scale from SQLite to PostgreSQL, add Redis caching, etc.
4. **Developer experience** - Auto-generated API docs, clear error messages, modular structure
5. **Future-proof** - Easy to add features like webhooks, admin panel, analytics, etc.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file:
```env
BOT_TOKEN=your_bot_token_from_botfather
CONSULTANT_USERNAME=@your_consultant_username
DATABASE_URL=sqlite:///bot.db
API_HOST=0.0.0.0
API_PORT=8000
```

3. Run the bot:
```bash
python main.py
```

4. Run the API server (optional, in another terminal):
```bash
python api_server.py
```

## API Documentation

Once the API server is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

- `bot/` - Bot handlers and logic
- `database/` - Database models and repositories
- `api/` - FastAPI endpoints
- `config/` - Configuration management

