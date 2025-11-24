# Statistical Arbitrage Pairs Trading Strategy

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

A Python implementation of a **Statistical Arbitrage (StatArb)** strategy using the **Pairs Trading** method. This project identifies cointegrated asset pairs, calculates the spread using a hedge ratio (OLS), and generates trading signals based on the Z-score of the spread.

## 📊 Strategy Overview

1.  **Data Ingestion**: Downloads historical Adjusted Close prices for two assets using `yfinance`.
2.  **Cointegration Test**: Uses the **Engle-Granger** two-step method to check if the pair is mean-reverting.
3.  **Spread Calculation**: Calculates the spread: $Spread = Y - (\beta \times X)$ where $\beta$ is the hedge ratio.
4.  **Z-Score Normalization**: Standardizes the spread to identify extreme deviations.
5.  **Signal Generation**:
    * **Short Spread**: When Z-Score > 2.0 (Expect spread to narrow)
    * **Long Spread**: When Z-Score < -2.0 (Expect spread to widen)
    * **Exit**: When Z-Score reverts to near 0 (Mean Reversion)

## 🛠️ Installation

1.  Clone the repository:
    ```bash
    git clone [https://github.com/ShreyashDhakate/pairs-trading-strategy.git](https://github.com/ShreyashDhakate/pairs-trading-strategy.git)
    cd pairs-trading-strategy
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

Run the main script to execute the backtest on the default pair (KO vs PEP ):

```bash
python main.py