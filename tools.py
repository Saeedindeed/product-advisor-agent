import json
from pathlib import Path

from langchain_core.tools import tool


CATALOG_PATH = Path(__file__).resolve().parent / "data" / "products.json"
CATALOG_COLUMNS = (
    "product_id", "category", "brand", "product_name", "description",
    "price_aed", "size", "how_to_use", "benefits", "problems_it_solves",
    "suitable_for", "product_url",
)


def load_products() -> list[dict]:
    with CATALOG_PATH.open(encoding="utf-8") as file:
        return json.load(file)["products"]


def format_product(product: dict) -> str:
    values = (product[column] for column in CATALOG_COLUMNS)
    return " | ".join(
        "; ".join(value) if isinstance(value, list) else str(value)
        for value in values
    )


@tool
def get_all_products() -> str:
    """Get the Sephora UAE catalogue with a header and one pipe-delimited row per product.

    Each row includes the brand, product ID, price in AED, size, usage,
    benefits, suitability, and the retailer listing URL.
    """
    return "\n".join([
        " | ".join(CATALOG_COLUMNS),
        *(format_product(product) for product in load_products()),
    ])


@tool
def get_product(product_id: str) -> str:
    """Look up a Sephora UAE catalogue item by its exact product ID.

    Returns a pipe-delimited product row with the brand, AED price, usage,
    suitability, and retailer listing URL, or a message if the ID is unknown.
    """
    for product in load_products():
        if product["product_id"] == product_id:
            return format_product(product)

    return f"Product with product_id '{product_id}' was not found."
