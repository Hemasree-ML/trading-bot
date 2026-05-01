# Binance Futures Trading Bot (Testnet)

## Description

This is a simple Python-based trading bot that places Market and Limit orders on Binance Futures Testnet using CLI inputs.

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Add your API keys in cli.py

## Usage

### Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 75000

## Features

* Market & Limit order support
* CLI-based input
* Logging of API requests and responses
* Error handling
