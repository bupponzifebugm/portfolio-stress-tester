# Portfolio Stress Tester: Calmar Ratio & Drawdown Analysis
# Author: [Your Name]
# Description: A risk management tool to quantify "Capital Preservation" across asset classes.
# It calculates Maximum Drawdown and Calmar Ratio to identify "underwater" risk.

import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def fetch_data(tickers, start_date):
    """
    Fetches historical closing prices.
    Uses 'Close' to avoid yfinance multi-ticker bug.
    """
    print(f"--- Fetching data for {tickers} ---")
    data = yf.download(tickers, start=start_date)['Close']
    return data

def calculate_drawdown(price_series):
    """
    Calculates the 'Underwater' curve and Max Drawdown.
    Returns:
        drawdown (Series): Percentage loss from the peak at every point in time.
        max_drawdown (float): The single worst percentage loss.
    """
    # Calculate the running maximum (The highest price SEEN SO FAR)
    running_max = price_series.cummax()
    
    # Calculate Drawdown (Percentage distance from that running max)
    drawdown = (price_series - running_max) / running_max
    
    # Find the Max Drawdown
    max_drawdown = drawdown.min()
    
    return drawdown, max_drawdown

def calculate_metrics(price_series):
    """
    Calculates CAGR and Calmar Ratio.
    """
    # Remove empty days (weekends/holidays) to prevent calculation errors
    clean_series = price_series.dropna()
    
    # Calculate CAGR (Compound Annual Growth Rate)
    days = (clean_series.index[-1] - clean_series.index[0]).days
    total_return = (clean_series.iloc[-1] / clean_series.iloc[0]) - 1
    cagr = (1 + total_return) ** (365.25 / days) - 1
    
    # Get Drawdown stats
    drawdown_curve, max_dd = calculate_drawdown(clean_series)
    
    # Calculate Calmar Ratio (Return / Risk)
    # We use abs() because max_dd is negative
    calmar = cagr / abs(max_dd)
    
    return cagr, max_dd, calmar, drawdown_curve

def plot_drawdowns(drawdown_data):
    """Plots the 'Underwater' Chart to visualize capital destruction."""
    plt.figure(figsize=(12, 6))
    
    for ticker in drawdown_data.columns:
        plt.plot(drawdown_data.index, drawdown_data[ticker], label=ticker, linewidth=1.5)

    # Add "Danger Zone"
    plt.axhline(-0.20, color='red', linestyle='--', alpha=0.5, label='Bear Market Threshold (-20%)')
    plt.fill_between(drawdown_data.index, -0.20, -1.00, color='red', alpha=0.05)

    plt.title('Portfolio Stress Test: Underwater Equity Curves (Drawdown Analysis)')
    plt.ylabel('Drawdown from Peak (%)')
    plt.xlabel('Date')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Save the chart for the README
    plt.savefig('drawdown_chart.png')
    print("\nChart saved as 'drawdown_chart.png'")
    plt.show()

if __name__ == "__main__":
    TICKERS = ['BTC-USD', 'GC=F', 'SPY']
    START_DATE = '2020-01-01'
    
    prices = fetch_data(TICKERS, START_DATE)
    
    print(f"\n{'Asset':<10} | {'CAGR (Return)':<15} | {'Max Drawdown':<15} | {'Calmar Ratio':<15}")
    print("-" * 60)
    
    all_drawdowns = pd.DataFrame()

    for ticker in TICKERS:
        cagr, max_dd, calmar, curve = calculate_metrics(prices[ticker])
        
        # Store for plotting
        all_drawdowns[ticker] = curve
        
        print(f"{ticker:<10} | {cagr:.2%}           | {max_dd:.2%}           | {calmar:.2f}")
        
    plot_drawdowns(all_drawdowns)