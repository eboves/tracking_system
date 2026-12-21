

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

# # print(sneaker)

# def ask_number(question, convert=int):

#     while True:
#         try:
#             num = convert(input(question).strip())
#             return num
#         except ValueError:
#             print("That's not a number.")

# # hola = ask_number("Enter distance: ", float)


# def parse_time(text):
#     time_to_parse = text.split(":")
#     if len(time_to_parse) > 3:
#         raise ValueError("Too many colon.")

#     seconds = 0
#     for t in time_to_parse:
#         seconds = seconds * 60 + int(t)
#     return seconds

# time_in_seconds = ask_number("Enter time (h:mm:ss or mm:ss): ", parse_time)


# print(time_in_seconds)

# def from_sec_to_text(seconds):
#     hour, rest = divmod(seconds, 3600)
#     minute, sec = divmod(rest, 60)

#     if hour:
#         return f"{hour}:{minute:02}:{sec:02}"
#     return f"{minute:02}:{sec:02}"


# time = from_sec_to_text(time_in_seconds)
# print(time)

# pace = from_sec_to_text(int(time_in_seconds/13.1))


# print(pace)

