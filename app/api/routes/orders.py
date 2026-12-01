from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session



from app.Schemas.order import OrderResponse, OrderCreate, OrderStatusUpdate
from app.database.dependecies import get_db
from app.repositories.order_repository import OrderRepository
from app.repositories.customer_repository import CustomerRepository

from app.services.order_management_service import (
    OrderManagementService,
    CustomerNotFoundError,
    OrderNotFoundError
)




router = APIRouter(
    prefix="/api/orders",
    tags=["Order Management"]
)


def get_order_service(db: Session):

    order_repository = OrderRepository(db)

    customer_repository = CustomerRepository(db)

    return OrderManagementService(
        order_repository,
        customer_repository
    )


@router.post(
    "/",
    response_model=OrderResponse,
    status_code=status.HTTP_201_CREATED
)
def create_order(
    request: OrderCreate,
    db: Session = Depends(get_db)
):

    service = get_order_service(db)

    try:

        order = service.create_order(
            request.model_dump()
        )

        return order

    except CustomerNotFoundError as error:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )


@router.get(
    "/",
    response_model=list[OrderResponse]
)
def get_all_orders(
    db: Session = Depends(get_db)
):

    service = get_order_service(db)

    return service.get_all_orders()


@router.get(
    "/{order_number}",
    response_model=OrderResponse
)
def get_order(
    order_number: str,
    db: Session = Depends(get_db)
):

    service = get_order_service(db)

    order = service.get_order(order_number)

    if order is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found."
        )

    return order


@router.patch(
    "/{order_number}/status",
    response_model=OrderResponse
)
def update_order_status(
    order_number: str,
    request: OrderStatusUpdate,
    db: Session = Depends(get_db)
):

    service = get_order_service(db)

    try:

        order = service.update_order_status(
            order_number,
            request.status
        )

        return order

    except OrderNotFoundError as error:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )

