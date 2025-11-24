import numpy as np
import pandas as pd
import yfinance as yf
import statsmodels.api as sm
from statsmodels.tsa.stattools import coint
import matplotlib.pyplot as plt
import seaborn as sns

class PairsTrader:
    def __init__(self, ticker1, ticker2, start_date, end_date):
        self.ticker1 = ticker1
        self.ticker2 = ticker2
        self.start_date = start_date
        self.end_date = end_date
        self.data = None
        self.spread = None
        self.zscore = None
    
    def download_data(self):
        """Downloads historical data for the pairs."""
        print(f"Downloading data for {self.ticker1} and {self.ticker2}...")
        tickers = f"{self.ticker1} {self.ticker2}"
        df = yf.download(tickers, start=self.start_date, end=self.end_date)['Adj Close']
        
        # Check if data download was successful
        if df.empty:
            raise ValueError("No data downloaded. Check ticker symbols or date range.")
            
        self.data = df.dropna()
        return self.data

    def check_cointegration(self):
        """
        Performs the Engle-Granger two-step cointegration test.
        Returns the p-value and the hedge ratio.
        """
        s1 = self.data[self.ticker1]
        s2 = self.data[self.ticker2]
        
        # Calculate Hedge Ratio using OLS
        s1 = sm.add_constant(s1)
        results = sm.OLS(s2, s1).fit()
        s1 = s1[self.ticker1] # Revert to original series for spread calc
        hedge_ratio = results.params[self.ticker1]
        
        # Perform Cointegration Test
        score, pvalue, _ = coint(s1, s2)
        
        return pvalue, hedge_ratio

    def generate_signals(self, hedge_ratio, entry_threshold=2.0, exit_threshold=0.5):
        """
        Calculates spread, z-score, and generates entry/exit signals.
        """
        s1 = self.data[self.ticker1]
        s2 = self.data[self.ticker2]
        
        # Calculate Spread
        self.spread = s2 - (hedge_ratio * s1)
        
        # Calculate Z-Score
        self.zscore = (self.spread - self.spread.mean()) / self.spread.std()
        
        # Create Signals DataFrame
        signals = pd.DataFrame(index=self.data.index)
        signals['zscore'] = self.zscore
        signals['long_entry'] = self.zscore < -entry_threshold
        signals['short_entry'] = self.zscore > entry_threshold
        signals['long_exit'] = self.zscore > -exit_threshold
        signals['short_exit'] = self.zscore < exit_threshold
        
        # Logic for positions: 1 = Long Spread, -1 = Short Spread, 0 = Flat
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

    def plot_performance(self, signals):
        """Generates plots for the Z-score and Trading Signals."""
        plt.figure(figsize=(12, 6))
        
        # Plot Z-Score
        self.zscore.plot(label='Z-Score', color='blue', alpha=0.6)
        
        # Plot Thresholds
        plt.axhline(0, color='black', lw=1)
        plt.axhline(2.0, color='red', linestyle='--', label='Short Entry (+2)')
        plt.axhline(-2.0, color='green', linestyle='--', label='Long Entry (-2)')
        plt.axhline(0.5, color='orange', linestyle='--', alpha=0.5)
        plt.axhline(-0.5, color='orange', linestyle='--', alpha=0.5)
        
        plt.title(f'Pairs Trading Z-Score: {self.ticker1} vs {self.ticker2}')
        plt.legend()
        plt.show()
        
        # Plot Positions
        plt.figure(figsize=(12, 4))
        signals['position'].plot(label='Position (1=Long, -1=Short)', color='purple')
        plt.title('Trading Positions Over Time')
        plt.yticks([-1, 0, 1])
        plt.legend()
        plt.show()