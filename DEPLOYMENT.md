# Deployment Guide for Render

This guide will help you deploy the Telegram bot to Render.

## Prerequisites

1. A Render account (sign up at https://render.com)
2. Your Telegram bot token from BotFather
3. A GitHub repository (optional, but recommended)

## Deployment Steps

### Option 1: Using render.yaml (Recommended)

1. **Push your code to GitHub** (if not already done):
   ```bash
   git add .
   git commit -m "Add Render deployment configuration"
   git push origin main
   ```

2. **Go to Render Dashboard**:
   - Visit https://dashboard.render.com
   - Click "New +" → "Blueprint"

3. **Connect your repository**:
   - Select your GitHub repository
   - Render will automatically detect the `render.yaml` file

4. **Configure Environment Variables**:
   - In the Render dashboard, go to your service
   - Navigate to "Environment" tab
   - Add the following environment variables:
     - `BOT_TOKEN`: Your Telegram bot token from BotFather
     - `CONSULTANT_USERNAME`: Your consultant username (e.g., `@your_username`)
     - `PROXY_URL`: (Optional) If you need a proxy

5. **Deploy**:
   - Render will automatically create the database and web service
   - The database connection string will be automatically set
   - Click "Apply" to start deployment

### Option 2: Manual Setup

1. **Create a PostgreSQL Database**:
   - In Render dashboard, click "New +" → "PostgreSQL"
   - Choose a name (e.g., `bot-database`)
   - Select "Free" plan
   - Click "Create Database"
   - Copy the "Internal Database URL"

2. **Create a Web Service**:
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: `telegram-bot`
     - **Environment**: `Python 3`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python main.py`
     - **Plan**: Free

3. **Set Environment Variables**:
   - In the web service, go to "Environment" tab
   - Add:
     - `BOT_TOKEN`: Your bot token
     - `CONSULTANT_USERNAME`: `@your_username`
     - `DATABASE_URL`: The Internal Database URL from step 1
     - `API_HOST`: `0.0.0.0`
     - `API_PORT`: `8000`
     - `PROXY_URL`: (Optional, leave empty if not needed)

4. **Deploy**:
   - Click "Create Web Service"
   - Wait for deployment to complete

## Post-Deployment

1. **Check Logs**:
   - Go to your service in Render dashboard
   - Click "Logs" tab to see bot activity
   - You should see: "Successfully connected! Bot: @YourBotName"

2. **Test Your Bot**:
   - Open Telegram and find your bot
   - Send `/start` command
   - Verify the bot responds correctly

## Troubleshooting

### Bot Not Responding

1. **Check Logs**: Look for errors in Render logs
2. **Verify BOT_TOKEN**: Make sure the token is correct
3. **Check Database Connection**: Ensure DATABASE_URL is set correctly
4. **Network Issues**: If you see "ServerDisconnectedError", this might be network-related. The bot will automatically retry.

### Database Connection Errors

1. **Verify DATABASE_URL**: Should be in format `postgresql://user:password@host:port/dbname`
2. **Check Database Status**: Ensure the database is running in Render dashboard
3. **Connection Pool**: The bot uses connection pooling, so temporary disconnects should auto-recover

### Environment Variables Not Working

1. **Restart Service**: After adding/changing env vars, restart the service
2. **Check Syntax**: Ensure no extra spaces or quotes in env var values
3. **Case Sensitivity**: Variable names are case-sensitive

## Notes

- **Free Plan Limitations**: 
  - Services spin down after 15 minutes of inactivity
  - First request after spin-down may take 30-60 seconds
  - Consider upgrading to paid plan for production use

- **Database**: 
  - Free PostgreSQL database has 90-day retention
  - For production, consider upgrading to a paid plan

- **Scaling**:
  - The bot is designed to handle multiple users
  - For high traffic, consider upgrading to a paid plan

## Support

If you encounter issues:
1. Check Render documentation: https://render.com/docs
2. Review bot logs in Render dashboard
3. Verify all environment variables are set correctly

