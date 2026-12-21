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
    run = Run("2026-12-21", "long", 0, 6300, 145, 2, 3, 3)
    with pytest.raises(ValueError):
        run.pace()

def test_distance_with_negative_values():
    run = Run("2026-12-21", "long", -5, 6300, 145, 2, 3, 3)
    with pytest.raises(ValueError):
        run.pace()

