from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.Schemas.customer import CustomerResponse, CustomerCreate
from app.database.dependecies import get_db
from app.repositories.customer_repository import CustomerRepository
from app.services.customer_service import (
    CustomerService,
    CustomerAlreadyExistsError
)




router = APIRouter(
    prefix="/api/customers",
    tags=["Customer Management"]
)


@router.post(
    "/",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_customer(
    request: CustomerCreate,
    db: Session = Depends(get_db)
):

    repository = CustomerRepository(db)

    service = CustomerService(repository)

    try:

        customer = service.create_customer(
            request.model_dump()
        )

        return customer

    except CustomerAlreadyExistsError as error:

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )


@router.get(
    "/",
    response_model=list[CustomerResponse]
)
def get_all_customers(
    db: Session = Depends(get_db)
):

    repository = CustomerRepository(db)

    service = CustomerService(repository)

    return service.get_all_customers()


@router.get(
    "/{customer_id}",
    response_model=CustomerResponse
)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):

    repository = CustomerRepository(db)

    service = CustomerService(repository)

    customer = service.get_customer(customer_id)

    if customer is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Customer not found."
        )

    return customer


