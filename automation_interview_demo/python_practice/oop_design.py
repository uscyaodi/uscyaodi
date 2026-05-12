from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum
from typing import Protocol


class PaymentStatus(str, Enum):
    AUTHORIZED = "authorized"
    DECLINED = "declined"


class PaymentGateway(Protocol):
    def authorize(self, amount: Decimal, currency: str) -> PaymentStatus:
        ...


@dataclass
class FakePaymentGateway:
    should_approve: bool = True
    authorizations: list[Decimal] = field(default_factory=list)

    def authorize(self, amount: Decimal, currency: str) -> PaymentStatus:
        self.authorizations.append(amount)
        return PaymentStatus.AUTHORIZED if self.should_approve else PaymentStatus.DECLINED


@dataclass(frozen=True)
class OrderLine:
    sku: str
    unit_price: Decimal
    quantity: int

    def total(self) -> Decimal:
        return self.unit_price * self.quantity


@dataclass
class CheckoutService:
    gateway: PaymentGateway
    currency: str = "USD"

    def submit(self, lines: list[OrderLine]) -> PaymentStatus:
        if not lines:
            raise ValueError("Order must contain at least one item")
        amount = sum((line.total() for line in lines), Decimal("0.00"))
        return self.gateway.authorize(amount, self.currency)
