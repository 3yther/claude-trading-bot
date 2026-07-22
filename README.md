# Claude Trading Bot

An automated day trading bot for Bitcoin (BTC/USDT) that uses Claude AI to analyze charts and generate trading signals.

## Key Features

- Paper trading mode with realistic slippage/fees
- Strict 1% risk per trade
- Daily circuit breaker
- Claude AI signal generation with news sentiment
- All trades logged for analysis

## Setup

```bash
git clone https://github.com/yourusername/claude-trading-bot.git
cd claude-trading-bot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Running

```bash
python bot.py
python backtest.py --pair BTC/USDT --days 365
pytest tests/
```

## Disclaimer

Cryptocurrency trading carries risk of loss.
