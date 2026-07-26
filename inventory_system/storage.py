import json
from models import Product, DigitalProduct, Inventory

def save_inventory(inventory: Inventory, filename: str = "data.json") -> None:
    data_to_save = []

    for product in inventory.get_all_products():
        data_to_save.append(product.to_dict())

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data_to_save, f, ensure_ascii=False, indent=4)

def load_inventory(filename: str = "data.json") -> Inventory:
    inv = Inventory()

    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        for item in data:
            if "download_link" in item:
                p = DigitalProduct(
                    product_id=item["product_id"],
                    name=item["name"],
                    price=item["price"],
                    download_link=item["download_link"]
                )
            else:
                p = Product(
                    product_id=item["product_id"],
                    name=item["name"],
                    price=item["price"],
                    quantity=item["quantity"]
                )

            inv.add_product(p)

    except (FileNotFoundError, json.JSONDecodeError):
        return inv

    return inv
