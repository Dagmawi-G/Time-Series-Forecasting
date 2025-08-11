import yfinance as yf

# Fetch data for TSLA, BND, and SPY
tsla = yf.download('TSLA', start='2015-07-01', end='2025-08-01')
bnd = yf.download('BND', start='2015-07-01', end='2025-08-01')
spy = yf.download('SPY', start='2015-07-01', end='2025-08-01')