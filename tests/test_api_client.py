
from src.api.api_client import APIClient
from src.api.extract_data import filter_customers


def test_products_api_returns_data():
    client = APIClient()

    products = client.get_all_pages("/products", "products")

    assert len(products) > 0
    assert "title" in products[0]
    assert "price" in products[0]


def test_customer_sensitive_fields_are_excluded():
    sample_users = [
        {
            "id": 1,
            "firstName": "John",
            "lastName": "Doe",
            "password": "secret123",
            "ssn": "123-45-6789",
            "bank": {"cardNumber": "123456"},
        }
    ]

    customers = filter_customers(sample_users)

    assert len(customers) == 1
    assert "firstName" in customers[0]
    assert "password" not in customers[0]
    assert "ssn" not in customers[0]
    assert "bank" not in customers[0]
