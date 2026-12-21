from dataclasses import dataclass
from typing import Optional

@dataclass
class Sneaker:
    brand : str
    model : str
    id : int | None = None

@dataclass
class Run:
    date:str
    run_type:str
    distance:float
    time:str
    avr_hr:int
    zone:int
    sneaker_id:Optional[int] = None

    def pace(self, time_in_seconds, distance):
        if distance == 0:
            raise ValueError("Enter a number bigger than 0.")
        return int(time_in_seconds/distance)
