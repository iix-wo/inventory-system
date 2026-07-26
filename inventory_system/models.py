class Product:
    def __init__(self, product_id: str, name: str, price: float, quantity: int) -> None:
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def update_stock(self, amount: int) -> None:
        new_quantity = self.quantity + amount
        if new_quantity < 0:
            raise ValueError("لا يمكن أن تنخفض الكمية تحت الصفر.")
        self.quantity = new_quantity

    def to_dict(self) -> dict:
        return {
            "product_id": self.product_id,
            "name": self.name,
            "price": self.price,
            "quantity": self.quantity,
        }

    def __str__(self) -> str:
        return f"{self.product_id} | {self.name} | {self.price} | {self.quantity}"

class DigitalProduct(Product):
    def __init__(self, product_id: str, name: str, price: float, download_link: str) -> None:
        super().__init__(product_id, name, price, quantity=0)
        self.download_link = download_link

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["download_link"] = self.download_link
        return data

    def __str__(self) -> str:
        return f"{self.product_id} | {self.name} | {self.price} | {self.download_link}"


class Inventory:
    def __init__(self) -> None:
        self.products = {}   # key = product_id , value = Product object

    def add_product(self, product: Product) -> None:
        if product.product_id in self.products:
            raise KeyError("هذا المنتج موجود مسبقاً.")
        self.products[product.product_id] = product

    def get_product(self, product_id: str) -> Product | None:
        return self.products.get(product_id)

    def get_all_products(self) -> list:
        return list(self.products.values())

    def sell_product(self, product_id: str, quantity: int) -> None:
        product = self.get_product(product_id)

        if product is None:
            raise KeyError("المنتج غير موجود.")

        # المنتج الرقمي لا يحتاج كمية
        if isinstance(product, DigitalProduct):
            return

        if product.quantity < quantity:
            raise ValueError("الكمية غير كافية في المخزون.")

        product.update_stock(-quantity)
