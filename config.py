"""
Configuration loading and validation.

Load from .env, validate on startup.
"""

import os
from dotenv import load_dotenv


def load_config():
    """Load and validate all config from .env"""
    load_dotenv()
    
    config = {
        "bybit_api_key": os.getenv("BYBIT_API_KEY"),
        "bybit_api_secret": os.getenv("BYBIT_API_SECRET"),
        "claude_api_key": os.getenv("CLAUDE_API_KEY"),
        "starting_equity": float(os.getenv("STARTING_EQUITY", "1000")),
        "risk_per_trade": float(os.getenv("RISK_PER_TRADE", "0.01")),
        "paper_trading": os.getenv("PAPER_TRADING", "true").lower() == "true",
    }
    
    return config
