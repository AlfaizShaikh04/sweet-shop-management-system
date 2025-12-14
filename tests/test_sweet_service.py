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
