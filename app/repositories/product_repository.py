from typing import Dict

from requests import session
from sqlalchemy import select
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








