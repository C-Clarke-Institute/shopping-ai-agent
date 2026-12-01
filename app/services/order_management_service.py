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
from uuid import uuid4

from app.repositories.order_repository import OrderRepository
from app.repositories.customer_repository import CustomerRepository


class CustomerNotFoundError(Exception):
    pass


class OrderNotFoundError(Exception):
    pass


class OrderManagementService:

    def __init__(
        self,
        order_repository: OrderRepository,
        customer_repository: CustomerRepository
    ):

        self.order_repository = order_repository
        self.customer_repository = customer_repository

    def create_order(self, order_data: dict):

        customer_id = order_data["customer_id"]

        customer = self.customer_repository.get_by_id(
            customer_id
        )

        if customer is None:

            raise CustomerNotFoundError(
                "Customer does not exist."
            )

        order_number = f"SH-{uuid4().hex[:8].upper()}"

        order_data["order_number"] = order_number

        order_data["status"] = "PROCESSING"

        return self.order_repository.create(order_data)

    def get_order(self, order_number: str):

        order = self.order_repository.get_by_order_number(
            order_number
        )

        return order

    def get_all_orders(self):

        return self.order_repository.get_all()

    def update_order_status(
        self,
        order_number: str,
        status: str
    ):

        order = self.order_repository.get_by_order_number(
            order_number
        )

        if order is None:

            raise OrderNotFoundError(
                "Order not found."
            )

        return self.order_repository.update_status(
            order,
            status
        )




