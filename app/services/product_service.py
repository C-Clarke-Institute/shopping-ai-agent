from app.repositories.category_repository import CategoryRepository
from app.repositories.product_repository import ProductRepository


class ProductNotFoundError(Exception):
    pass

class CategoryNotFoundError(Exception):
    pass

class DuplicatesSKUError(Exception):
    pass


class ProductService:

    def __init__(self, product_repo: ProductRepository, category_repo : CategoryRepository):

        self.product_repository = product_repo
        self.category_repository = category_repo

    def create_product(self, product_data : dict) :

        exsisting_product = self.product_repository.get_by_sku(
            product_data["sku"]
        )

        if exsisting_product:
            raise DuplicatesSKUError(
                "A product with this SKU already exists")

        category = self.category_repository.get_by_id(
            product_data["category_id"]
        )

        if category is None:

            raise CategoryNotFoundError(
                "category does not exists"

            )

        return self.product_repository.create(product_data)

    def get_all_products(self):

        return self.product_repository.get_all()

    def get_product(self, product_id: int):

        product = self.product_repository.get_by_id(
            product_id
        )

        if product is None or not product.is_active:
            raise ProductNotFoundError(
                "Product not found."
            )

        return product

    def update_product(self, product_id: int, update_data: dict):

        product = self.get_product(product_id)

        if not update_data:
            return product

        for field in ["name", "price", "stock_quantity", "category_id"]:

            if field in update_data and update_data[field] is None:
                raise ValueError(
                    f"{field} cannot be null."
                )

        if "category_id" in update_data:

            category = self.category_repository.get_by_id(
                update_data["category_id"]
            )

            if category is None:
                raise CategoryNotFoundError(
                    "Category does not exist."
                )

        return self.product_repository.update(
            product,
            update_data
        )

    def deactivate_product(self, product_id: int):

        product = self.get_product(product_id)

        return self.product_repository.deactivate(product)