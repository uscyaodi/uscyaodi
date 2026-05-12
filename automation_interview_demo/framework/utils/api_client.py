from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


@dataclass
class EcommerceApiClient:
    base_url: str
    timeout_seconds: float = 5.0

    def _url(self, path: str) -> str:
        return f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"

    def get_products(self) -> list[dict[str, Any]]:
        response = requests.get(self._url("/api/products"), timeout=self.timeout_seconds)
        response.raise_for_status()
        return response.json()

    def create_product(self, product: dict[str, Any]) -> dict[str, Any]:
        response = requests.post(self._url("/api/products"), json=product, timeout=self.timeout_seconds)
        response.raise_for_status()
        return response.json()

    def create_order(self, payload: dict[str, Any]) -> dict[str, Any]:
        response = requests.post(self._url("/api/orders"), json=payload, timeout=self.timeout_seconds)
        response.raise_for_status()
        return response.json()
