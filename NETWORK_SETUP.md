# Network Setup Guide

## Problem Detected

Your network **cannot reach** Telegram's API servers (`api.telegram.org:443`).

Test results show:
- ✗ TCP connection to api.telegram.org:443 - **FAILED**
- ✗ Ping test - **FAILED**

This is why the bot cannot start.

## Solutions

### Solution 1: Use a Proxy (Recommended)

If Telegram is blocked in your region/network, you need a proxy or VPN.

#### Step 1: Install proxy support (if using SOCKS proxy)

```bash
pip install aiohttp-socks
```

#### Step 2: Create/Edit `.env` file

Create a `.env` file in the project root with:

```env
# Required
BOT_TOKEN=your_bot_token_from_botfather
CONSULTANT_USERNAME=@your_consultant_username

# Database
DATABASE_URL=sqlite:///bot.db

# API Server
API_HOST=0.0.0.0
API_PORT=8000

# PROXY CONFIGURATION - Add this line
PROXY_URL=http://your_proxy_host:proxy_port
```

**Proxy Format Examples:**

- HTTP proxy: `PROXY_URL=http://127.0.0.1:7890`
- HTTPS proxy: `PROXY_URL=https://proxy.example.com:8080`
- SOCKS5 proxy: `PROXY_URL=socks5://127.0.0.1:1080`
- With auth: `PROXY_URL=http://username:password@proxy.example.com:8080`

#### Common Proxy Tools:

1. **V2Ray / V2RayN** - Popular in restricted regions
2. **Clash** - Cross-platform proxy client
3. **SSR/Shadowsocks** - Lightweight proxy
4. **Corporate Proxy** - Ask your IT department

### Solution 2: Use a VPN

1. Connect to a VPN that allows access to Telegram
2. Run the bot while VPN is active
3. No code changes needed

### Solution 3: Check Firewall

```powershell
# Check Windows Firewall (Run as Administrator)
Get-NetFirewallRule | Where-Object {$_.DisplayName -like "*Python*"}

# Temporarily disable firewall to test (NOT RECOMMENDED for production)
Set-NetFirewallProfile -Profile Domain,Public,Private -Enabled False
```

### Solution 4: Use a Different Network

- Try mobile hotspot
- Use a different WiFi network
- Contact network administrator

## After Configuration

Once you have a proxy configured:

1. Make sure proxy is running
2. Add `PROXY_URL` to your `.env` file
3. For SOCKS proxy, install: `pip install aiohttp-socks`
4. Run the bot: `python main.py`

## Testing Connectivity

Test if proxy works:

```powershell
# Test with curl (if proxy is at 127.0.0.1:7890)
curl -x http://127.0.0.1:7890 https://api.telegram.org
```

## Need Help?

Common issues:
- **SOCKS proxy not working**: Install `pip install aiohttp-socks`
- **Still timing out**: Check proxy is running and accessible
- **Different error**: Share the new error message

---

**Current Status**: Network connectivity to Telegram API is blocked. You must use a proxy or VPN to proceed.

