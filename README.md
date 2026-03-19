# PrimeTrade AI

Basic CLI scaffold for a trading bot project.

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
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python cli.py --symbol BTCUSDT --side buy --quantity 1
```
