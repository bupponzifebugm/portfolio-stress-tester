# Portfolio Stress Tester & Calmar Ratio Engine

## 🛡️ Project Overview
**Objective:** To quantify the downside risk and "pain thresholds" of various asset classes (Crypto, Commodities, Equities) using the **Calmar Ratio** and **Maximum Drawdown**.

**Context:** Standard volatility metrics (like Sharpe Ratio) often mask tail risk. A high-return asset is useless to a fund if its drawdown forces a liquidation. This tool calculates "Capital Preservation" metrics to identify assets that offer growth without catastrophic risk.

## 🔑 Key Findings (Risk Analysis)
Comparing Bitcoin (BTC), Gold (GC=F), and the S&P 500 (SPY) from 2020-2024:

1.  **The Volatility Trap:** While Bitcoin offered the highest absolute returns (CAGR > 60%), it suffered a **Catastrophic Drawdown of -76%**. This makes it unsuitable for short-term liability matching.
2.  **The Safe Haven:** Gold demonstrated superior capital preservation properties with a Max Drawdown of only **-20%**, acting as an effective portfolio stabilizer.
3.  **Risk-Adjusted Winner:** When adjusting for the severity of crashes, **Bitcoin's Calmar Ratio (0.87)** was competitive, but its **Recovery Time** (years spent underwater) poses a significant liquidity risk.

## 📉 Visualization: The "Underwater" Chart
*The graph below visualizes periods of capital destruction. The Red Zone indicates a Bear Market (>20% loss).*

![Drawdown Chart](drawdown_chart.png)

## 🛠️ Methodology
1.  **Drawdown Algorithm:** Implemented a rolling-max algorithm to calculate the percentage loss from the asset's all-time high at every time step.
2.  **Calmar Optimization:** Calculated the Calmar Ratio ($\frac{CAGR}{MaxDD}$) to penalize assets with deep crashes, regardless of their upside.
3.  **Stress Visualization:** Plotted underwater equity curves to visually assess "time to recovery."

## 💻 Tech Stack
* **Python:** Core Logic
* **Pandas:** Time-series data handling
* **YFinance:** Data ingestion
* **Matplotlib:** Visualization of risk curves

## 🚀 How to Run
1.  Clone the repo:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/portfolio-stress-tester.git](https://github.com/YOUR_USERNAME/portfolio-stress-tester.git)
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the analysis:
    ```bash
    python main.py
    ```