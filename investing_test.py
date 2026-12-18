

########### PRACTICING WITH YFINANCE LIBRARY ##############

# import yfinance as yfinance

# user_input = input("Please enter stock ticket (AAPL): ").strip().upper()
# shares_to_buy = int(input("Please enter the amount of shares to by: ").strip())
# ticket = yf.Ticker(user_input)
# price = ticket.info.get("open")

# portfolio_worth = shares_to_buy * price


# if price is None:
#     print("Please enter a valid ticket.")
# else:
#     print(f"Stock price: {price}, amount of shares bought: {shares_to_buy}. Portfolio worth: {portfolio_worth}")



########### PRACTICING WITH DATETIME ##############


# from datetime import date

# today_date = str(date.today())

# print(type(today_date))
# print(today_date)

########### PRACTICING WITH CODE ##############

# distance = input("Enter distance (for Km type 2.5k): ").strip()
# if "k" in distance:
#     number = distance.split('k')
#     print(float(number[0])/1.6)
# else:
#     print("this did not work")

from sneakers import view_sneaker
from db import connect
from running import add_run

# def get_sneaker_name_from_id(id):
#     with connect() as conn:
#         cur = conn.execute("SELECT model FROM Sneakers WHERE id = ?", (id,))
#         sneaker = cur.fetchall()
#     if not sneaker:
#         return "Sneaker not in DATABASE"
#     for id in sneaker:
#         return id[0]
    

# sneaker = get_sneaker_name_from_id(2)
# print(sneaker)

def ask_number(question):

    while True:
        try:
            num = float(input(question).strip())
            if num:
                return
        except ValueError:
            print("That's not a number.")
            
hola = ask_number("Enter distance: ")
