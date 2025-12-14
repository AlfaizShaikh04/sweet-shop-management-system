def setup_function():
    _reset_sweets()


from app.sweets.service import (
    add_sweet,
    list_sweets,
    purchase_sweet,
    search_sweets,
    _reset_sweets,
)



from app.sweets.service import add_sweet, list_sweets


def test_add_sweet_creates_new_sweet():
    sweet = add_sweet(
        name="Ladoo",
        category="Indian",
        price=10.0,
        quantity=100
    )

    assert sweet.id is not None
    assert sweet.name == "Ladoo"
    assert sweet.quantity == 100

def test_list_sweets_returns_added_sweets():
    add_sweet(
        name="Ladoo",
        category="Indian",
        price=10.0,
        quantity=100
    )

    sweets = list_sweets()

    assert len(sweets) == 1
    assert sweets[0].name == "Ladoo"

import pytest
from app.sweets.service import add_sweet, purchase_sweet


def test_purchase_sweet_reduces_quantity():
    sweet = add_sweet(
        name="Barfi",
        category="Indian",
        price=15.0,
        quantity=2
    )

    updated = purchase_sweet(sweet.id)

    assert updated.quantity == 1


def test_purchase_fails_when_out_of_stock():
    sweet = add_sweet(
        name="Jalebi",
        category="Indian",
        price=12.0,
        quantity=0
    )

    with pytest.raises(ValueError):
        purchase_sweet(sweet.id)

from app.sweets.service import add_sweet, search_sweets


def test_search_sweets_by_name():
    add_sweet("Rasgulla", "Indian", 20.0, 10)
    add_sweet("Chocolate Bar", "Western", 30.0, 5)

    results = search_sweets(name="ras")

    assert len(results) == 1
    assert results[0].name == "Rasgulla"


def test_search_sweets_by_category():
    add_sweet("Kaju Katli", "Indian", 25.0, 8)
    add_sweet("Brownie", "Western", 40.0, 6)

    results = search_sweets(category="indian")

    assert all(s.category == "Indian" for s in results)


def test_search_sweets_by_price_range():
    add_sweet("Peda", "Indian", 10.0, 10)
    add_sweet("Cake", "Western", 50.0, 4)

    results = search_sweets(min_price=5.0, max_price=20.0)

    assert len(results) == 1
    assert results[0].name == "Peda"
