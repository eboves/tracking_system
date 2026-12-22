from models import Sneaker, Run
import pytest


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
        Run("2026-12-21", "long", 0, 6300, 145, 2, 3, 3)

def test_distance_with_negative_values():
    
    with pytest.raises(ValueError):
        Run("2026-12-21", "long", -5, 6300, 145, 2, 3, 3)     

def test_empty_sneaker_model():

    with pytest.raises(ValueError):
        Sneaker("Hoka", "")  

def test_zone_zero_is_rejected():
    
    with pytest.raises(ValueError): 
        Run("2026-12-22", "long", 5, 560, 144, 0, 2, 4)

def test_zone_greater_than_5():
    
    with pytest.raises(ValueError):
        Run("2026-12-22", "long", 13.1, 6300, 145, 6, 3, 5)

def test_duration_zero_is_rejected():
    
    with pytest.raises(ValueError):
        Run("2026-12-22", "long", 13.1, 0, 145, 2, 4, 6)

def test_empty_sneaker_brand():
    with pytest.raises(ValueError):
        Sneaker("", "Bondi 8", 2)