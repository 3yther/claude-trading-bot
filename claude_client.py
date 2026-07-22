"""
Claude API integration.

Handles:
- Chart data formatting
- API calls to Claude Fable 5
- JSON response validation
- Retry logic
"""

import json
from anthropic import Anthropic

client = Anthropic()


def get_trading_signal(candles, indicators, market_data):
    """Call Claude Fable 5 for trading signal. Returns: Validated JSON response or None"""
    # TODO: Implement
    pass


def validate_response_schema(response):
    """Ensure response matches expected JSON schema."""
    # TODO: Implement
    pass
