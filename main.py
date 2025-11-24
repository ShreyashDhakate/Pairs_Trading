from strategy import PairsTrader

def main():
    # Configuration
    TICKER_1 = 'KO'  # SPDR Gold Shares
    TICKER_2 = 'PEP'  # VanEck Gold Miners ETF
    START_DATE = '2020-01-01'
    END_DATE = '2023-01-01'
    
    print("--- Starting Pairs Trading Analysis ---")
    
    # Initialize Strategy
    trader = PairsTrader(TICKER_1, TICKER_2, START_DATE, END_DATE)
    
    # 1. Download Data
    data = trader.download_data()
    print(f"Data downloaded. Shape: {data.shape}")
    
    # 2. Check Cointegration
    pvalue, hedge_ratio = trader.check_cointegration()
    print(f"Cointegration P-Value: {pvalue:.5f}")
    print(f"Hedge Ratio: {hedge_ratio:.4f}")
    
    if pvalue < 0.05:
        print("✅ Pairs are cointegrated. Proceeding with strategy...")
    else:
        print("⚠️ Pairs are NOT cointegrated. Strategy may not be valid.")
    
    # 3. Generate Signals
    signals = trader.generate_signals(hedge_ratio)
    print("Signals generated.")
    
    # 4. Plot Results
    print("Plotting results...")
    trader.plot_performance(signals)

if __name__ == "__main__":
    main()