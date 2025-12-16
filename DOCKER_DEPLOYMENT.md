# Docker Deployment Guide

This guide explains how to deploy the Telegram AdBot to Render using Docker.

## Prerequisites

1. [Docker](https://docs.docker.com/get-docker/) installed locally (for testing)
2. Render account with a free plan
3. Telegram Bot Token from [@BotFather](https://t.me/botfather)

## Environment Variables Required

Set these environment variables in your Render service:

### Required
- `BOT_TOKEN`: Your Telegram bot token from BotFather
- `DATABASE_URL`: Automatically provided by Render PostgreSQL database

### Optional
- `PROXY_URL`: Proxy URL if deploying from a restricted network
- `CONSULTANT_USERNAME`: Default consultant username (default: "@consultant")

## Local Testing with Docker

### 1. Set up environment variables
Edit `docker-compose.yml` and replace `YOUR_BOT_TOKEN_HERE` with your actual bot token from [@BotFather](https://t.me/botfather).

For production on Render, set these as environment variables in the Render dashboard.

### 2. Build and run with Docker Compose
```bash
# Build and start the bot
docker-compose up --build

# Or run in background
docker-compose up -d --build
```

### 3. Check logs
```bash
docker-compose logs -f telegram-bot
```

### 4. Stop the containers
```bash
docker-compose down
```

## Deploying to Render

### Option 1: Using Render Dashboard

1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click "New" → "Web Service"
3. Connect your GitHub repository
4. Choose "Docker" as the runtime
5. Set environment variables in the dashboard
6. Deploy

### Option 2: Using render.yaml

1. Push your code to GitHub with the updated `render.yaml`
2. Go to [Render Dashboard](https://dashboard.render.com)
3. Click "New" → "Blueprint"
4. Connect your repository
5. Render will automatically detect and deploy using the `render.yaml` configuration

## File Structure

```
.
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Local development setup
├── render.yaml            # Render deployment configuration
├── .dockerignore          # Files to exclude from Docker build
├── requirements.txt       # Python dependencies
├── main.py               # Bot entry point
├── api_server.py        # API server entry point
└── ...                   # Other application files
```

## Troubleshooting

### Bot not connecting
- Check `BOT_TOKEN` is correct
- Verify internet connectivity
- **Proxy issues**: If you see proxy connection errors, ensure `PROXY_URL` is not set in Docker environment. The Dockerfile and docker-compose.yml are configured to disable proxies for containerized deployment.

### Local development with proxy
If you need a proxy for local development outside Docker:
- Start your proxy server (e.g., on localhost:10808)
- Set `PROXY_URL=socks5://host.docker.internal:10808` in docker-compose.yml environment
- Note: Use `host.docker.internal` instead of `127.0.0.1` when running in Docker

### Database connection issues
- Ensure `DATABASE_URL` is set correctly
- Check database credentials
- Verify PostgreSQL database is running

### Build failures
- Check Docker is installed and running
- Verify all dependencies are in `requirements.txt`
- Check `.dockerignore` isn't excluding necessary files

## Health Checks

The Docker container includes health checks that run every 30 seconds. You can monitor the service health in the Render dashboard.

## Logs

View application logs in the Render dashboard under your service's "Logs" tab.
