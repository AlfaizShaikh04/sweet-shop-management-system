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
    sweets = list_sweets()
    assert len(sweets) >= 1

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
