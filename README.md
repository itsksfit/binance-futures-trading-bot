# Binance Futures Testnet Trading Bot

## 📌 Overview

This is a Python-based CLI trading bot that places **MARKET** and **LIMIT** orders on **Binance Futures Testnet (USDT-M)**. 

The application follows a clean modular structure with separation of concerns and includes a user confirmation step before executing trades to prevent accidental orders.

---
## 🏗 Architecture

The project is structured into multiple layers:

- CLI Layer (`cli.py`)
- Validation Layer (`validators.py`)
- Order Builder (`orders.py`)
- Binance API Client (`client.py`)
- Logging System (`logging_config.py`)

---

## 📁 Project Structure


trading_bot/
│
├── bot/
│ ├── client.py
│ ├── validators.py
│ ├── orders.py
│ ├── logging_config.py
│
├── cli.py
├── README.md
├── pyproject.toml
├── uv.lock


---

## ⚙️ Setup Instructions (Using uv)

### 1️⃣ Create Virtual Environment

```bash
uv venv
2️⃣ Activate Environment

Windows

.venv\Scripts\activate

Mac/Linux

source .venv/bin/activate
3️⃣ Install Dependencies
uv sync
🔐 Environment Variables

Create a .env file in the project root:

BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret

⚠ Keys must be generated from:

https://testnet.binancefuture.com

▶️ Run Examples
MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 60000
🛑 Order Confirmation Feature

Before placing an order, the bot displays the order summary and asks for confirmation:

Are you sure you want to place this order? (yes/no):

Typing yes proceeds with order execution.

Any other input cancels the order.

This feature simulates production-level safety checks to prevent accidental trades.

📝 Logging

All API requests and responses are logged to:

logs/trading_bot.log

Logs include:

Timestamp

Log level

Order payload

API response

🛡 Features Implemented

✔ MARKET orders

✔ LIMIT orders

✔ BUY & SELL support

✔ CLI-based execution

✔ Structured modular design

✔ Logging to file

✔ Exception handling

✔ Order confirmation before execution

🧠 Assumptions

Using USDT-M Futures Testnet

Minimum notional requirement enforced by Binance

GTC (Good Till Cancelled) used for LIMIT orders


---

# 🎯 Now Your README Reflects:

✔ Core requirements  
✔ Safety enhancement  
✔ Production awareness  

This actually increases your shortlist chances.

---

If you want next, I can:

- 🔥 Give you the exact interview questions they may ask  
- 🔥 Help you prepare answers  
- 🔥 Rate your project like a strict evaluator  

You’ve built something solid.
