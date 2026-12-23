from models import Sneaker, Run
import pytest


def make_run(date="2026-12-23", run_type="easy", distance=5.0, duration_seconds=6300, avg_hr=145, zone=2, sneaker_id=2):
    return Run(date, run_type, distance, duration_seconds, avg_hr, zone, sneaker_id)

def test_pace_working():

    run1 = Run("2026-12-21", "long", 13.1, 6300, 145, 2, 1, 1)
    assert run1.pace() == 480

def test_sneaker_brand():
    sneaker = Sneaker("Hoka", "Bondi 8", 1)
    assert sneaker.brand == "Hoka"

def test_run_without_id():
    run = Run("2026-12-21", "long", 13.1, 6300, 145, 2, 2)
    assert run.id is None

def test_distance_value_zero():
   
    with pytest.raises(ValueError):
        make_run(distance = 0)

def test_distance_with_negative_values():
    
    with pytest.raises(ValueError):
        make_run(distance = -5)

def test_empty_sneaker_model():

    with pytest.raises(ValueError):
        Sneaker("Hoka", "")  

def test_zone_zero_is_rejected():
    
    with pytest.raises(ValueError, match="Zone"): 
        make_run(zone = 0)

def test_zone_greater_than_5():
    
    with pytest.raises(ValueError):
        make_run(zone = 6)
        
def test_duration_zero_is_rejected():
    
    with pytest.raises(ValueError):
        make_run(duration_seconds = 0)
        
def test_empty_sneaker_brand():
    with pytest.raises(ValueError):
        Sneaker("", "Bondi 8", 2)

def test_total_miles_under_400_only_this_sneaker():
    sneaker = Sneaker("Hoka", "Bondi 8", id=1)
    runs = [
        make_run(distance=5, sneaker_id=1),
        make_run(distance=10, sneaker_id=1),
        make_run(distance=5, sneaker_id=2),
    ]

    assert sneaker.total_miles(runs) == 15

def test_total_miles_no_run_this_sneaker():
    sneaker = Sneaker("Hoka", "Bondi 8", id=2)
    runs = []

    assert sneaker.total_miles(runs) == 0

def test_total_miles_exactly_400():
    sneaker = Sneaker("Hoka", "Bondi 8", id=3)
    runs = [
       
        make_run(distance=300, sneaker_id=3),
        make_run(distance=100, sneaker_id=3),
        make_run(distance=100, sneaker_id=2),
    ]
    assert sneaker.total_miles(runs) == 400
    assert sneaker.is_worn_out(runs) is True

def test_total_miles_above_400_only_this_sneaker():
    sneaker = Sneaker("Hoka", "Bondi 8", id=1)
    runs = [
        make_run(distance=350, sneaker_id=1),
        make_run(distance=100, sneaker_id=1),
        make_run(distance=100, sneaker_id=2),
      
    ]

    assert sneaker.total_miles(runs) == 450

def test_sneaker_is_worn_down():
    sneaker = Sneaker("Hoka", "Bondi 8", id=1)
    runs = [
        make_run(distance=350, sneaker_id=1),
        make_run(distance=100, sneaker_id=1),
        make_run(distance=100, sneaker_id=2),
    ]
    assert sneaker.is_worn_out(runs) is True


def test_sneaker_is_still_good_to_use():
    sneaker = Sneaker("Hoka", "Bondi 8", id=1)
    runs = [
        make_run(distance=35, sneaker_id=1),
        make_run(distance=100, sneaker_id=1),
        make_run(distance=100, sneaker_id=2),
       
    ]
    assert sneaker.is_worn_out(runs) is False