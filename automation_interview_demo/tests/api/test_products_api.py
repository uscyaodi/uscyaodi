from __future__ import annotations

import pytest
import requests

from framework.utils.api_client import EcommerceApiClient
from framework.utils.data_builders import ProductBuilder, checkout_payload


pytestmark = [pytest.mark.api]


@pytest.fixture()
def api(config) -> EcommerceApiClient:
    return EcommerceApiClient(config.base_url)


def test_product_catalog_returns_products(require_running_app, api: EcommerceApiClient) -> None:
    products = api.get_products()
    assert isinstance(products, list)
    assert all("id" in product and "price" in product for product in products)


@pytest.mark.regression
def test_admin_can_create_product(require_running_app, api: EcommerceApiClient) -> None:
    product = ProductBuilder().with_unique_name().build()
    created = api.create_product(product)
    assert created["name"] == product["name"]
    assert created["stock"] == product["stock"]


@pytest.mark.regression
def test_create_order_reduces_risk_by_validating_required_customer_fields(require_running_app, api: EcommerceApiClient) -> None:
    products = api.get_products()
    if not products:
        pytest.skip("No products are available to order")

    payload = checkout_payload(products[0]["id"])
    payload["customer"]["email"] = ""

    response = requests.post(f"{api.base_url}/api/orders", json=payload, timeout=5)
    assert response.status_code == 400
    assert "email" in response.text.lower()
