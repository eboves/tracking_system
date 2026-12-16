import yfinance as yf



user_input = input("Please enter stock ticket (AAPL): ").strip().upper()
shares_to_buy = int(input("Please enter the amount of shares to by: ").strip())
ticket = yf.Ticker(user_input)
price = ticket.info.get("open")

portfolio_worth = shares_to_buy * price


if price is None:
    print("Please enter a valid ticket.")
else:
    print(f"Stock price: {price}, amount of shares bought: {shares_to_buy}. Portfolio worth: {portfolio_worth}")