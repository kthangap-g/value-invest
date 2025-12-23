import yfinance as yf
import pandas as pd

# Define the ticker symbol
ticker_symbol = 'VBR' # Example: Vanguard Small-Cap Value ETF

# Get the historical market data
ticker_data = yf.Ticker(ticker_symbol)

# Get today's quote data (live price information may require a different API call, this provides historical/current snapshot)
# Fetch the last day's info
hist = ticker_data.history(period="1d")

if not hist.empty:
    current_price = hist['Close'][0]
    print(f"The current close price for {ticker_symbol} is: ${current_price:.2f}")
    print(f"hist : {hist}")
else:
    print(f"Could not retrieve data for {ticker_symbol}")
