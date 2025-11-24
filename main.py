from strategy import PairsTrader

def main():
    # --- CONFIGURATION ---
    TICKER_1 = 'KO'   # Coca-Cola
    TICKER_2 = 'PEP'  # Pepsi
    # Setting a recent 1-year period for backtesting
    START_DATE = '2020-01-01'
    END_DATE = '2025-01-01'
    INITIAL_CAPITAL = 1000  # Starting with $1000
    
    print(f"--- Starting Backtest for {TICKER_1} vs {TICKER_2} ---")
    
    # Initialize
    trader = PairsTrader(TICKER_1, TICKER_2, START_DATE, END_DATE, INITIAL_CAPITAL)
    
    # 1. Get Data
    trader.download_data()
    
    # 2. Check Cointegration
    pvalue, hedge_ratio = trader.check_cointegration()
    print(f"Cointegration P-Value: {pvalue:.4f}")
    if pvalue > 0.05:
        print("WARNING: Pair may not be cointegrated. Results may be unreliable.")

    # 3. Generate Signals
    signals = trader.generate_signals(hedge_ratio)
    
    # 4. Backtest & Calculate Profit
    signals, profit, roi = trader.backtest_portfolio(signals, hedge_ratio)
    
    print("-" * 30)
    print(f"INITIAL CAPITAL: ${INITIAL_CAPITAL}")
    print(f"FINAL VALUE:     ${signals['portfolio_value'].iloc[-1]:.2f}")
    print(f"NET PROFIT:      ${profit:.2f}")
    print(f"RETURN (ROI):    {roi:.2f}%")
    print("-" * 30)
    
    # 5. Show Graphs
    trader.plot_results(signals, TICKER_1, TICKER_2)

if __name__ == "__main__":
    main()