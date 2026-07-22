"""
SQLite database for trade tracking.

Tables:
- trades: entry, exit, P&L, signals
- research: market regime, sentiment, on-chain
- decisions: all decisions including skipped trades
"""


def init_database():
    """Create tables if they don't exist."""
    # TODO: Implement
    pass


def log_trade(trade_data):
    """Log executed trade."""
    # TODO: Implement
    pass


def log_decision(decision_data):
    """Log decision (executed or skipped)."""
    # TODO: Implement
    pass


def get_account_state():
    """Get current equity, open position, consecutive losses."""
    # TODO: Implement
    pass
