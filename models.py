from dataclasses import dataclass

@dataclass
class Sneaker:
    brand: str
    model: str
    id: int | None = None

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

    def pace(self):
        if self.distance <= 0.0:
            raise ValueError("Distance must be greater than 0.")
        return int(self.duration_seconds/self.distance)
