from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.customer import Customer


class CustomerRepository:

    def __init__(self, session: Session):
        self.session = session

    def create(self, customer_data: dict) -> Customer:

        customer = Customer(**customer_data)

        self.session.add(customer)

        self.session.commit()

        self.session.refresh(customer)

        return customer

    def get_by_id(self, customer_id: int) -> Customer | None:

        statement = select(Customer).where(
            Customer.id == customer_id
        )

        return self.session.scalar(statement)

    def get_by_email(self, email: str) -> Customer | None:

        statement = select(Customer).where(
            Customer.email == email
        )

        return self.session.scalar(statement)

    def get_all(self) -> list[Customer]:

        statement = select(Customer).order_by(Customer.id)

        return list(self.session.scalars(statement).all())


