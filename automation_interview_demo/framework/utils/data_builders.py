from __future__ import annotations

from dataclasses import dataclass, asdict
from uuid import uuid4


@dataclass(frozen=True)
class ProductBuilder:
    name: str = "Interview Training Hoodie"
    category: str = "Apparel"
    price: float = 49.99
    stock: int = 12
    image: str = "https://example.com/hoodie.png"
    description: str = "Durable hoodie for automation practice."

    def with_unique_name(self, prefix: str = "QA Demo Product") -> "ProductBuilder":
        return ProductBuilder(
            name=f"{prefix} {uuid4().hex[:6]}",
            category=self.category,
            price=self.price,
            stock=self.stock,
            image=self.image,
            description=self.description,
        )

    def build(self) -> dict[str, object]:
        return asdict(self)


def checkout_payload(product_id: str, quantity: int = 1) -> dict[str, object]:
    return {
        "items": [{"productId": product_id, "quantity": quantity}],
        "customer": {
            "name": "Ada Lovelace",
            "email": "ada@example.com",
            "phone": "555-0100",
            "address": "1 Algorithm Ave",
        },
    }
