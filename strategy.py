"""
Strategy rules and risk management.

Pure functions for:
- Entry signal validation
- Exit condition checking
- Position sizing
- Circuit breaker logic
"""

def validate_signal(signal):
    """Validate Claude's signal JSON. Returns: (is_valid, reason)"""
    # TODO: Implement
    pass


def calculate_position_size(entry_price, stop_price, account_equity, risk_pct=0.01):
    """Calculate position size in BTC. Formula: size = (equity * risk_pct) / abs(entry - stop)"""
    # TODO: Implement
    pass


def check_risk_reward(entry, stop, target):
    """Check if risk:reward ratio >= 2.0"""
    # TODO: Implement
    pass


def check_circuit_breaker(daily_pnl, daily_loss_limit=0.05):
    """Check if daily loss exceeded."""
    # TODO: Implement
    pass


def check_consecutive_losses(loss_count, max_consecutive=3):
    """Check if max consecutive losses exceeded."""
    # TODO: Implement
    pass
