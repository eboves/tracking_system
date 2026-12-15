import yfinance as yf



user_input = input("Please enter stock ticket (AAPL): ").strip().upper()

ticket = yf.Ticker(user_input)
price = ticket.info.get("open")

if price is None:
    print("Please enter a valid ticket.")
else:
    print(price)