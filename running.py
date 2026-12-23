from db import connect
from datetime import date
from sneakers import view_sneaker
from helpers import ask_number
from repository import SqliteRunRepository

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
    result = SqliteRunRepository()
    runs = result.list()

    if not runs:
        print("Not runs recorded yet")
    else:
        for run in runs:
            print(f"{run.id} - Date: {run.date} - Run Type: {run.run_type} - Distance: {run.distance} miles - Time: {run.duration_seconds} min - Average Heart Rate: {run.avg_hr} - Zone: {run.zone} - Sneakers: {get_sneaker_name_from_id(run.sneaker_id)} - Pace: {convert_to_hours(run.pace())}")

# - Pace: {convert_to_hours(run.pace)}