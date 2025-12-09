"""Find local proxy by scanning common ports."""
import socket
import sys

COMMON_PROXY_PORTS = [
    (7890, "Clash (HTTP)"),
    (7891, "Clash (SOCKS5)"),
    (10809, "V2RayN (HTTP)"),
    (10808, "V2RayN (SOCKS5)"),
    (1080, "Shadowsocks/SOCKS5"),
    (1087, "V2Ray (HTTP)"),
    (8080, "Generic HTTP Proxy"),
    (8118, "Privoxy"),
    (9050, "Tor"),
]

def check_port(port):
    """Check if a port is open on localhost."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        return result == 0
    except:
        return False

print("=" * 60)
print("Scanning for Local Proxy Servers")
print("=" * 60)

found_proxies = []

for port, name in COMMON_PROXY_PORTS:
    sys.stdout.write(f"Checking port {port:5d} ({name})... ")
    sys.stdout.flush()
    if check_port(port):
        print("[OPEN]")
        if "HTTP" in name:
            found_proxies.append(f"http://127.0.0.1:{port}")
        elif "SOCKS" in name:
            found_proxies.append(f"socks5://127.0.0.1:{port}")
    else:
        print("[Closed]")

print("=" * 60)

if found_proxies:
    print("\n[SUCCESS] Found potential proxy servers:")
    for proxy in found_proxies:
        print(f"  {proxy}")
    
    print("\n[CONFIG] To use with the bot, create .env file:")
    print("=" * 60)
    print("BOT_TOKEN=your_token_here")
    print("CONSULTANT_USERNAME=@username")
    print(f"PROXY_URL={found_proxies[0]}")
    print("=" * 60)
    
    # If SOCKS proxy found, remind about installation
    if any('socks' in p for p in found_proxies):
        print("\n[WARNING] For SOCKS proxy, install: pip install aiohttp-socks")
else:
    print("\n[NOT FOUND] No local proxy found on common ports.")
    print("\nSuggestions:")
    print("1. Make sure your VPN/proxy tool is running")
    print("2. Check your VPN settings for proxy port")
    print("3. Try V2RayN, Clash, or similar tool")

