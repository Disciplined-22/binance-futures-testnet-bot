# PrimeTrade AI (Binance Futures Testnet)

Simplified trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M) with structured modules, logging, and CLI validation.

## Structure

```text
.
├── .env
├── .gitignore
├── requirements.txt
├── README.md
├── cli.py
└── bot/
    ├── __init__.py
    ├── client.py
    ├── orders.py
    ├── validators.py
    └── logging_config.py
```

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Environment

Create a `.env` file with your Testnet API credentials:

```env
BINANCE_API_KEY=your_testnet_key
BINANCE_API_SECRET=your_testnet_secret
```

## Run

Market order example:

```bash
python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

Limit order example:

```bash
python3 cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 66900
```

## Logging

All requests, responses, and errors are written to `trading_bot.log`.
Include this file with at least one MARKET and one LIMIT order run for submission.

## Assumptions

- Uses Binance Futures Testnet (USDT-M).
- Uses `python-binance` with `testnet=True` to target the Futures Testnet API base URL.
