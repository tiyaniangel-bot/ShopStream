
import json
from pathlib import Path

from src.api.api_client import APIClient


CUSTOMER_FIELDS = [
    "id",
    "firstName",
    "lastName",
    "age",
    "gender",
    "email",
    "phone",
    "username",
    "address",
    "university",
    "company",
    "role",
]


def save_json(data, filename):
    output_dir = Path("data/raw")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / filename

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print(f"Saved {len(data)} records to {output_path}")


def filter_customers(users):
    """Keep only approved customer fields."""
    return [
        {
            field: user.get(field)
            for field in CUSTOMER_FIELDS
        }
        for user in users
    ]


def main():
    client = APIClient()

    print("Extracting products...")
    products = client.get_all_pages("/products", "products")
    save_json(products, "products.json")

    print("Extracting customers...")
    users = client.get_all_pages("/users", "users")
    customers = filter_customers(users)
    save_json(customers, "users.json")

    print("Extracting carts...")
    carts = client.get_all_pages("/carts", "carts")
    save_json(carts, "carts.json")

    print("\nExtraction completed successfully!")


if __name__ == "__main__":
    main()
