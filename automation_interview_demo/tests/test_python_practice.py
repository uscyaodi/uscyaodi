from __future__ import annotations

from decimal import Decimal

import pytest

from python_practice.algorithms import binary_search, is_valid_parentheses, shortest_path, two_sum
from python_practice.data_structures import CartItem, cart_total, group_orders_by_status, moving_average, top_k_words
from python_practice.oop_design import CheckoutService, FakePaymentGateway, OrderLine, PaymentStatus


pytestmark = [pytest.mark.practice]


def test_top_k_words_counts_normalized_terms() -> None:
    assert top_k_words("Cart cart checkout, cart payment", 2) == [("cart", 3), ("checkout", 1)]


def test_group_orders_by_status() -> None:
    orders = [{"id": "1", "status": "New"}, {"id": "2", "status": "Shipped"}]
    assert group_orders_by_status(orders)["New"] == [{"id": "1", "status": "New"}]


def test_moving_average() -> None:
    assert moving_average([10, 20, 30, 40], 2) == [15.0, 25.0, 35.0]


def test_cart_total_uses_decimal_for_money() -> None:
    items = [CartItem("sku-1", "Ball", Decimal("19.99"), 2)]
    assert cart_total(items, Decimal("0.10")) == Decimal("43.98")


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [([2, 7, 11, 15], 9, (0, 1)), ([3, 2, 4], 6, (1, 2)), ([1, 2], 99, None)],
)
def test_two_sum(nums: list[int], target: int, expected: tuple[int, int] | None) -> None:
    assert two_sum(nums, target) == expected


@pytest.mark.parametrize(("value", "expected"), [("([]){}", True), ("([)]", False)])
def test_is_valid_parentheses(value: str, expected: bool) -> None:
    assert is_valid_parentheses(value) is expected


def test_binary_search() -> None:
    assert binary_search([1, 3, 5, 7], 5) == 2
    assert binary_search([1, 3, 5, 7], 6) == -1


def test_shortest_path_bfs() -> None:
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    assert shortest_path(graph, "A", "D") in (["A", "B", "D"], ["A", "C", "D"])


def test_checkout_service_uses_dependency_injection() -> None:
    gateway = FakePaymentGateway()
    service = CheckoutService(gateway)
    status = service.submit([OrderLine("sku-1", Decimal("12.00"), 2)])
    assert status == PaymentStatus.AUTHORIZED
    assert gateway.authorizations == [Decimal("24.00")]
