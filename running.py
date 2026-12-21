from db import connect
from datetime import date
from sneakers import view_sneaker
from helpers import ask_number

def get_sneaker_name_from_id(id):
    with connect() as conn:
        cur = conn.execute("SELECT model FROM Sneakers WHERE id = ?", (id,))
        sneaker = cur.fetchall()
    if not sneaker:
        return "Sneaker not in database"
    for id in sneaker:
        return id[0]

# This function take a string like "1:45:50" and convert it into seconds.
def parse_time(text):
    "1:45:50"
    time_to_parse = text.split(":")
    if len(time_to_parse) > 3:
        raise ValueError("too many colons")
    seconds = 0
    for t in time_to_parse:
        seconds = seconds * 60 + int(t)
    return seconds


def convert_to_hours(seconds):
    hour, rest = divmod(seconds, 3600)
    min, sec = divmod(rest, 60)

    if hour:
        return f"{hour}:{min:02}:{sec:02}"
    return f"{min:02}:{sec:02}"






# def ask_number(question, convert=int):
#     while True:
#         try:
#             num = convert(input(question).strip())
#             return num
#         except ValueError:
#             print("Enter a valid number.")

def add_run():
    print("Sneakers ID-SNEAKER BRAND-SNEAKER MODEL")
    view_sneaker()
    run_date = str(date.today())
    run_type = input("Enter type of Run (Long): ").strip()
    distance = ask_number("Enter distance: ", float)
    time_running = ask_number("Enter time ran in minutes: ")
    ave_hr = ask_number("Enter average heart rate: ")
    running_zone = ask_number("Enter running zone: ")
    sneaker_id = ask_number("Enter sneaker id: ")

    with connect() as conn:
        cur = conn.execute("""INSERT INTO Runs 
        (date, run_type, distance, time, avg_hr, zone, sneaker_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        
        """, (run_date, run_type, distance, time_running, ave_hr, running_zone, sneaker_id))
    
def edit_run():
    print("Edtting a run...")


def delete_run():
    view_runs()
    id = input("Enter Runs ID: ")
    with connect() as conn:
        conn.execute("""
            DELETE FROM Runs WHERE id = ?""", (id,))
        
def view_runs():
    with connect() as conn:
        cur = conn.execute("""
            SELECT id, date, run_type, distance, time, avg_hr, zone, sneaker_id FROM Runs

""")
        result = cur.fetchall()
    if not result:
        print("Not runs recorded yet")
    else:
        for id, date, run_type, distance, time, avg_hr, zone, sneaker_id in result:
            print(f"{id} - Date: {date} - Run Type: {run_type} - Distance: {distance} miles - Time: {time} min - Average Heart Rate: {avg_hr} - Zone: {zone} - Sneakers: {get_sneaker_name_from_id(sneaker_id)}")