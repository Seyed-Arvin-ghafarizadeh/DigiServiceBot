"""Test Telegram API connectivity with optional proxy support."""
import asyncio
import sys
from aiohttp import ClientSession, ClientTimeout, TCPConnector
from aiohttp.client_exceptions import ClientConnectorError
import ssl
import certifi


async def test_connection(proxy=None):
    """Test connection to Telegram API."""
    url = "https://api.telegram.org"
    
    print("=" * 60)
    print("Telegram API Connection Test")
    print("=" * 60)
    print(f"Testing connection to: {url}")
    if proxy:
        print(f"Using proxy: {proxy}")
    else:
        print("No proxy configured (direct connection)")
    print("-" * 60)
    
    timeout = ClientTimeout(total=30, connect=15)
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    connector = TCPConnector(ssl=ssl_context)
    
    try:
        async with ClientSession(
            connector=connector,
            timeout=timeout
        ) as session:
            print("Attempting connection...")
            
            kwargs = {}
            if proxy:
                kwargs['proxy'] = proxy
            
            async with session.get(url, **kwargs) as response:
                status = response.status
                print(f"✓ Connection successful!")
                print(f"  Status Code: {status}")
                print(f"  Headers: {dict(response.headers)}")
                print("\n✓ Telegram API is reachable!")
                return True
                
    except ClientConnectorError as e:
        print(f"✗ Connection failed!")
        print(f"  Error: {e}")
        print("\nPossible causes:")
        print("  1. Telegram API is blocked in your network")
        print("  2. Firewall is blocking the connection")
        print("  3. Proxy is not configured or not working")
        print("\nSuggested actions:")
        print("  - Use a VPN or proxy")
        print("  - Check firewall settings")
        print("  - Try a different network")
        return False
        
    except Exception as e:
        print(f"✗ Unexpected error: {type(e).__name__}: {e}")
        return False
    
    finally:
        print("=" * 60)


async def main():
    """Run connection tests."""
    # Test 1: Direct connection
    print("\n📡 Test 1: Direct Connection (No Proxy)")
    success = await test_connection()
    
    # Test 2: With proxy (if provided)
    if len(sys.argv) > 1:
        proxy_url = sys.argv[1]
        print("\n📡 Test 2: With Proxy")
        success = await test_connection(proxy=proxy_url)
    else:
        print("\n💡 Tip: To test with proxy, run:")
        print("   python test_connection.py http://proxy_host:port")
    
    if not success:
        print("\n⚠️  You need a proxy or VPN to use this bot.")
        print("📖 See NETWORK_SETUP.md for detailed instructions.")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())

