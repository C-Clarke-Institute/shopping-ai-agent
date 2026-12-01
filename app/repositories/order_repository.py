from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.order import Order


class OrderRepository:

    def __init__(self, session: Session):
        self.session = session

    def create(self, order_data: dict) -> Order:

        order = Order(**order_data)

        self.session.add(order)

        self.session.commit()

        self.session.refresh(order)

        return order

    def get_by_order_number(
        self,
        order_number: str
    ) -> Order | None:

        statement = select(Order).where(
            Order.order_number == order_number
        )

        return self.session.scalar(statement)

    def get_all(self) -> list[Order]:

        statement = select(Order).order_by(Order.id)

        return list(self.session.scalars(statement).all())

    def update_status(
        self,
        order: Order,
        status: str
    ) -> Order:

        order.status = status

        self.session.commit()

        self.session.refresh(order)

        return order


