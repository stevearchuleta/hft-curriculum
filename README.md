# HFT Backtester — Week 1

Run `notebooks/01_intro.ipynb` after installing requirements.

# hft-curriculum

A six-month, hands-on High-Frequency Trading (HFT) curriculum that progresses from market microstructure to exchange simulation. The repository contains Jupyter notebooks, a minimal backtest engine, toy strategies, and optional Docker support for reproducible runs.

---

## Order of Operations (Week 1 → Week 6)

### Week 1 — Market Microstructure + Python
1. Create/activate a Python virtual environment **or** use Docker (see below).
2. Install dependencies: `pip install -r requirements.txt`
3. Open Jupyter: `jupyter lab` (or run the Docker recipe).
4. Work through: `notebooks/01_intro.ipynb`
   - Load tick data, compute **mid** and **spread**.
   - Visualize **Mid-Price Over Time** and **Spread Over Time**.
   - Add **rolling spread mean** and a **rolling volatility proxy**.
   - Build a **toy mean-reversion** z-score on spread.
5. (Optional) Run the end-to-end driver script: `python run_backtest.py`

### Week 2 — Backtesting Engine (toy strategies)
- Notebook: `notebooks/02_strategy_dev.ipynb`
- Extend the engine to record PnL paths, add transaction costs, and serialize results.

### Week 3 — Networking Basics + Linux Optimization
- Measure latency, tune NIC and kernel parameters. Tools: `htop`, `ethtool`, `taskset`.

### Week 4 — C++ Fundamentals
- Port critical Python logic into C++; profile with `perf` and call from Python.

### Week 5 — KDB+/q or FPGA Exposure
- Choose a throughput path: **software** (KDB+/q) or **hardware** (RTL basics / FPGA).

### Week 6 — Simulate Real Exchange
- Integrate with IBKR or FIX (QuickFIX) on paper endpoints; build order/ack round-trips.

---

## Repo Layout


