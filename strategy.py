import numpy as np
import pandas as pd
import yfinance as yf
import statsmodels.api as sm
from statsmodels.tsa.stattools import coint
import matplotlib.pyplot as plt

class PairsTrader:
    def __init__(self, ticker1, ticker2, start_date, end_date, initial_capital=1000):
        self.ticker1 = ticker1
        self.ticker2 = ticker2
        self.start_date = start_date
        self.end_date = end_date
        self.initial_capital = initial_capital
        self.data = None
        self.spread = None
        self.zscore = None
        self.results = None

    def download_data(self):
        print(f"Downloading data for {self.ticker1} and {self.ticker2}...")
        tickers = f"{self.ticker1} {self.ticker2}"
        # Using 'Close' to fix the yfinance update issue
        df = yf.download(tickers, start=self.start_date, end=self.end_date)['Close']
        
        if df.empty:
            raise ValueError("No data downloaded.")
            
        self.data = df.dropna()
        return self.data

    def check_cointegration(self):
        # Calculate Hedge Ratio
        s1 = self.data[self.ticker1]
        s2 = self.data[self.ticker2]
        s1 = sm.add_constant(s1)
        results = sm.OLS(s2, s1).fit()
        hedge_ratio = results.params[self.ticker1]
        
        # Cointegration Test
        s1_raw = self.data[self.ticker1]
        score, pvalue, _ = coint(s1_raw, s2)
        return pvalue, hedge_ratio

    def generate_signals(self, hedge_ratio):
        s1 = self.data[self.ticker1]
        s2 = self.data[self.ticker2]
        
        # 1. Calculate Spread & Z-Score
        self.spread = s2 - (hedge_ratio * s1)
        self.zscore = (self.spread - self.spread.mean()) / self.spread.std()
        
        # 2. Generate Signals
        signals = pd.DataFrame(index=self.data.index)
        signals['zscore'] = self.zscore
        signals['long_entry'] = self.zscore < -2.0
        signals['short_entry'] = self.zscore > 2.0
        signals['long_exit'] = self.zscore > -0.5
        signals['short_exit'] = self.zscore < 0.5
        
        # 3. Determine Positions (1 = Long, -1 = Short, 0 = Flat)
        position = 0
        positions = []
        for i in range(len(signals)):
            if signals['long_entry'].iloc[i]:
                position = 1
            elif signals['short_entry'].iloc[i]:
                position = -1
            elif signals['long_exit'].iloc[i] and position == 1:
                position = 0
            elif signals['short_exit'].iloc[i] and position == -1:
                position = 0
            positions.append(position)
            
        signals['position'] = positions
        return signals

    def backtest_portfolio(self, signals, hedge_ratio):
        """Simulates the portfolio performance starting with $1000."""
        print("Calculating profit and loss...")
        
        # Calculate daily returns of the individual assets
        asset_returns = self.data.pct_change()
        
        # Strategy Return = Position * (Return_Stock2 - HedgeRatio * Return_Stock1)
        # We shift position by 1 because we enter at Close, so PnL starts next day
        strategy_returns = signals['position'].shift(1) * (
            asset_returns[self.ticker2] - hedge_ratio * asset_returns[self.ticker1]
        )
        
        # Calculate Equity Curve
        portfolio_value = (1 + strategy_returns).cumprod() * self.initial_capital
        signals['portfolio_value'] = portfolio_value
        
        # Calculate Total Return
        total_return = portfolio_value.iloc[-1] - self.initial_capital
        roi = (total_return / self.initial_capital) * 100
        
        return signals, total_return, roi

    def plot_results(self, signals, ticker1, ticker2):
        """Plots Z-Score, Signals, and Equity Curve in one window."""
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

        # Plot 1: Z-Score and Entry/Exit Thresholds
        signals['zscore'].plot(ax=ax1, color='blue', alpha=0.6, label='Z-Score')
        ax1.axhline(2.0, color='red', linestyle='--', label='Short Entry (+2)')
        ax1.axhline(-2.0, color='green', linestyle='--', label='Long Entry (-2)')
        ax1.axhline(0, color='black', lw=1)
        ax1.set_title(f'StatArb Signals: {ticker1} vs {ticker2}')
        ax1.legend(loc='upper left')

        # Plot 2: Portfolio Value ($)
        signals['portfolio_value'].plot(ax=ax2, color='green', lw=2)
        ax2.set_title(f'Portfolio Performance (Start: ${self.initial_capital})')
        ax2.set_ylabel('Portfolio Value ($)')
        ax2.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.show()