import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_futures_client():
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")
    
    if not api_key or not api_secret:
        raise ValueError("API Key or Secret Key missing from environment variables.")
    
    # Passing testnet=True routes all commands directly to the testnet URL
    return Client(api_key, api_secret, testnet=True)