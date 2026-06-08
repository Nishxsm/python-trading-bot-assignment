# Binance Futures Testnet Trading Bot

## Overview

This project is a simplified trading bot built in Python that interacts with the Binance Futures Testnet (USDT-M).

The application allows users to place MARKET and LIMIT orders through a command-line interface while maintaining a clean project structure, logging API activity, validating user inputs, and handling errors gracefully.

---

## Features

* Place MARKET orders
* Place LIMIT orders
* Support BUY and SELL order sides
* Command Line Interface (CLI) using argparse
* Input validation
* API request and response logging
* Error handling for invalid inputs and API failures
* Retrieve and display final order details

---

## Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   └── trading.log
│
├── tests/
│   ├── test_connection.py
│   ├── test_market_order.py
│   ├── test_limit_order.py
│   ├── test_order_status.py
│   ├── test_validator.py
│   └── test_logging.py
│
├── cli.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

---

## Requirements

* Python 3.x
* Binance Futures Testnet Account
* Binance API Key and Secret Key

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd trading_bot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key
```

---

## Binance Testnet Configuration

The application connects to the Binance Futures Testnet endpoint:

```text
https://testnet.binancefuture.com
```

API credentials should be generated from the Binance Demo/Futures Testnet environment.

---

## Usage

### MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### MARKET SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### LIMIT BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### LIMIT SELL Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

---

## Example Output

```text
===== ORDER REQUEST =====
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

===== INITIAL RESPONSE =====
Order ID : 14498766578
Status   : NEW

===== FINAL ORDER DETAILS =====
Final Status : FILLED
Executed Qty : 0.0010
Avg Price    : 63371.600000

SUCCESS
```

---

## Logging

All API requests, responses, and errors are logged to:

```text
logs/trading.log
```

Example:

```text
INFO - MARKET ORDER REQUEST
INFO - MARKET ORDER RESPONSE
ERROR - Invalid side supplied
```

---

## Validation Rules

The application validates:

* Order side must be BUY or SELL
* Order type must be MARKET or LIMIT
* Quantity must be greater than zero
* LIMIT orders require a price

---

## Error Handling

The application handles:

* Invalid user inputs
* Binance API errors
* Network failures
* Missing parameters
* Invalid order configurations

---

## Assumptions

* The application is intended for Binance Futures Testnet only.
* USDT-M Futures contracts are used.
* API credentials are supplied through environment variables.
* Users have sufficient testnet balance available.

---

## Author

Python Developer Intern Assignment Submission
