from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class CartItem:
    sku: str
    name: str
    price: Decimal
    quantity: int

    @property
    def subtotal(self) -> Decimal:
        return self.price * self.quantity


def top_k_words(text: str, k: int) -> list[tuple[str, int]]:
    words = [word.strip(".,!?;:").lower() for word in text.split()]
    return Counter(word for word in words if word).most_common(k)


def group_orders_by_status(orders: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    grouped: defaultdict[str, list[dict[str, str]]] = defaultdict(list)
    for order in orders:
        grouped[order["status"]].append(order)
    return dict(grouped)


def moving_average(values: list[float], window_size: int) -> list[float]:
    if window_size <= 0:
        raise ValueError("window_size must be positive")
    if window_size > len(values):
        return []

    window: deque[float] = deque()
    total = 0.0
    averages: list[float] = []

    for value in values:
        window.append(value)
        total += value
        if len(window) > window_size:
            total -= window.popleft()
        if len(window) == window_size:
            averages.append(round(total / window_size, 2))
    return averages


def cart_total(items: list[CartItem], tax_rate: Decimal = Decimal("0.00")) -> Decimal:
    subtotal = sum((item.subtotal for item in items), Decimal("0.00"))
    return (subtotal * (Decimal("1.00") + tax_rate)).quantize(Decimal("0.01"))
