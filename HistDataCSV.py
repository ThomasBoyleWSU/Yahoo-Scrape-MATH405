import yfinance as yf

if __name__ == "__main__":
    ticker_symbol = input("Ticker Symbol:")
    interval = input("Interval (eg. 1d, 1mo, 1y):")
    start = input("Start Date (yyyy-mm-dd):")

    # Download daily data for AAPL from Jan 1, 2024 to today
    data = yf.download(ticker_symbol, start=start, interval=interval)

    data.to_csv(f'{ticker_symbol}_historical_data.csv')

