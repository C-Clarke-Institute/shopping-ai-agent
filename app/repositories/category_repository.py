from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.category import Category


class CategoryRepository:

    def __init__(self, session: Session):
        self.session = session

    def create(self, category_data: dict):

        category = Category(**category_data)

        self.session.add(category)

        self.session.commit()

        self.session.refresh(category)

        return category

    def get_by_id(self, category_id: int):

        statement = select(Category).where(
            Category.id == category_id
        )

        return self.session.scalar(statement)

    def get_by_name(self, name: str):

        statement = select(Category).where(
            Category.name == name
        )

        return self.session.scalar(statement)

    def get_all(self):

        statement = select(Category).order_by(
            Category.name
        )

        return list(self.session.scalars(statement).all())
