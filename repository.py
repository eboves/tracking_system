from db import connect
from models import Run


class SqliteRunRepository:
    def list(self):
        with connect() as conn:
            rows = conn.execute("""
                    SELECT date, run_type, distance, time, avg_hr, zone, sneaker_id, id FROM Runs

""").fetchall()
        runs = []

        for date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id, id in rows:
            run = Run(date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id, id)
            runs.append(run)

        return runs   
