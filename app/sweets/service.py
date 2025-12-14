class Sweet:
    def __init__(self, sweet_id: int, name: str, category: str, price: float, quantity: int):
        self.id = sweet_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity


_sweets = {}
_next_id = 1


def add_sweet(name: str, category: str, price: float, quantity: int):
    global _next_id

    sweet = Sweet(
        sweet_id=_next_id,
        name=name,
        category=category,
        price=price,
        quantity=quantity
    )

    _sweets[_next_id] = sweet
    _next_id += 1

    return sweet


def list_sweets():
    return list(_sweets.values())

def purchase_sweet(sweet_id: int):
    if sweet_id not in _sweets:
        raise ValueError("Sweet not found")

    sweet = _sweets[sweet_id]

    if sweet.quantity <= 0:
        raise ValueError("Sweet out of stock")

    sweet.quantity -= 1
    return sweet
