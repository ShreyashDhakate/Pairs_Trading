# 🧮 Statistical Arbitrage — Pairs Trading Strategy

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)  

A Python implementation of a **Statistical Arbitrage (StatArb)** strategy using **Pairs Trading**.  
The project identifies cointegrated asset pairs, computes spreads with OLS hedge ratios, generates trading signals, and evaluates long-term backtest performance.

---

## 📑 Table of Contents

- [Introduction](#introduction)  
- [Strategy Overview](#📊-strategy-overview)  
- [Results](#📁-results)  
- [Installation](#🛠️-installation)  
- [Usage](#🚀-usage)  
- [Features](#✨-features)  
- [Project Structure](#📂-project-structure)  
- [Dependencies](#📦-dependencies)  
- [Future Improvements](#🔮-future-improvements)  
- [License](#📜-license)

---

## Introduction

Pairs trading is a **market-neutral** strategy built on statistical relationships between two assets.  
If two highly correlated assets deviate beyond their typical relationship, the strategy enters positions expecting **mean reversion**.

This repository automates:

- Data ingestion  
- Cointegration testing  
- Hedge ratio estimation  
- Spread modeling & Z-score signals  
- Backtesting & results visualization

---

## 📊 Strategy Overview

1. **Data Ingestion**  
   Loads historical price data using `yfinance`.

2. **Cointegration Test**  
   Uses **Engle–Granger** method to verify mean reversion.

3. **Spread Calculation**  
   \
   \[
   \text{Spread} = Y - (\beta \times X)
   \]
   \

4. **Z-Score Normalization**  
   Detects extreme deviations from mean spread.

5. **Trading Rules**  
   - **Short Spread** when Z-Score > 2  
   - **Long Spread** when Z-Score < -2  
   - **Exit** when Z-Score → 0  

---

## 📁 Results

### 📈 Trading Signals & Spread Charts
![Charts](results/Charts.png)

### 📉 Portfolio Returns (5 Years)
![Returns](results/returns_for_5_yrs.png)

---

## 🛠️ Installation

```bash
git clone https://github.com/ShreyashDhakate/Pairs_Trading
cd Pairs_Trading
pip install -r requirements.txt
```

---

## 🚀 Usage

Run the main backtest:

```bash
python main.py
```

---

## ✨ Features

- Automatic pair selection  
- Engle–Granger cointegration test  
- OLS hedge ratio estimation  
- Dynamic Z-Score thresholds  
- Built-in backtest engine  
- Visual performance outputs  

---

## 📂 Project Structure

```
Pairs_Trading/
│
├── data/                     # Downloaded market data
├── results/                  # Strategy output charts
│   ├── Charts.png
│   └── returns_for_5_yrs.png
│
├── main.py                   # Entry point for backtesting
├── strategy.py               # Core trading logic
├── analysis.py               # Statistical analysis utilities
├── requirements.txt
└── README.md
```

---

## 📦 Dependencies

- Python 3.8+  
- pandas  
- numpy  
- statsmodels  
- matplotlib  
- yfinance  

Install via:

```bash
pip install -r requirements.txt
```

---

## 🔮 Future Improvements

- Add rolling hedge ratio (Kalman Filter)  
- Multi-pair selection & ranking  
- Performance benchmarking vs S&P500  
- Automated hyperparameter optimization  
- Equity curve breakdown & metrics table  

---
