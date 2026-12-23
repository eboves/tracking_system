from dataclasses import dataclass


MAX_SNEAKER_MILES = 400

@dataclass
class Sneaker:
    brand: str
    model: str
    id: int | None = None

    def __post_init__(self):
        if not self.brand:
            raise ValueError("Brand can not be empty.")
        if not self.model:
            raise ValueError("Model can not be empty")

    def total_miles(self, runs):
        total = 0
        for run in runs:
            if run.sneaker_id == self.id:
                total = total + run.distance
        return total

    def is_worn_out(self, runs):
        return self.total_miles(runs) >= MAX_SNEAKER_MILES
           
@dataclass
class Run:
    date: str
    run_type: str
    distance: float
    duration_seconds: int
    avg_hr: int
    zone: int
    # sneaker_id:Optional[int] = None --> this is another way to create the code below.
    sneaker_id: int # by removing the None, it forces the sneaker to have an id
    id: int | None = None

    def __post_init__(self):
        if self.distance <= 0:
            raise ValueError("Distance must be greater than 0.")
        if self.duration_seconds <= 0:
            raise ValueError("Duration must be greater than 0.")
        if not 1 <= self.zone <= 5:
            raise ValueError("Zone must be between 1 and 5.")

    def pace(self):
        return int(self.duration_seconds/self.distance)
