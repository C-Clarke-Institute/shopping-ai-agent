from decimal import Decimal

from sqlalchemy import select, or_, func
from sqlalchemy.orm import Session

from app.models import Product


class ProductRepository:

    def __init__(self, session : Session):
        self.session = session

    def create(self, product_data : dict):

        product = Product(**product_data)

        self.session.add(product)
        self.session.commit()

        self.session.refresh(product)
        return  product

    def get_by_id(self,product_id:int):

        statement = select(Product).where(Product.id == product_id)

        return self.session.scalar(statement)

    def get_by_sku(self, sku: int):

        statement = select(Product).where(Product.sku == sku)

        return self.session.scalar(statement)

    def get_all(self):

        statement = select(Product).where(Product.is_active == True).order_by(Product.id)

        return list(self.session.scalar(statement).all())

    def update(self, product: Product, update_data: dict):

        for key, value in update_data.items():
            setattr(product, key,value)

        self.session.commit()
        self.session.refresh(product)
        return product

    def deactivate(self, product : Product):

        product.is_active  = False

        self.session.commit()
        self.session.refresh(product)
        return  product

    def search(self,
               keyword : str | None = None,
               category_id : int | None = None,
               min_price : Decimal | None = None,
               max_price : Decimal | None = None,
               in_stock : bool | None = None,
               page : int = 1,
               page_size : int = 10 ):

        statement = select(Product).where(Product.is_active.is_(True))

        #keyword search
        if keyword:

            search_term = f"%{keyword.strip()}%"
            statement = statement.where(or_(
                Product.name.ilike(search_term),
                Product.description.ilike(search_term)
            ))

        #category filter
        if category_id is not None:

            statement = statement.where(
                Product.category_id == category_id
            )

        if min_price is not  None:
            statement = statement.where(
                Product.price >= min_price
            )

        statement = statement.where(
            Product.price <= max_price
        )

        if in_stock is True:

            statement = statement.where(
                Product.stock_quantity > 0
            )

        elif in_stock is False:

            statement = statement.where(
                Product.stock_quantity == 0
            )

        #Count matching products
        count_statement = select(func.count()).select_from(
            statement.order_by(None).subquery()
        )

        total  = self.session.scalar(count_statement)

        #Pagination
        statement = statement.order_by(Product.id).offset(
            (page - 1 ) * page_size
        ).limit(
            page_size
        )

        products = list(self.session.scalars(statement).all())

        return products,total







