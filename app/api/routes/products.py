from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.Schemas.product import CategoryResponse, CategoryCreate, ProductResponse, ProductCreate, ProductUpdate
from app.database.dependecies import get_db
from app.repositories.category_repository import CategoryRepository
from app.repositories.product_repository import ProductRepository
from app.services.product_service import ProductService, DuplicatesSKUError, CategoryNotFoundError, ProductNotFoundError

router = APIRouter(
    prefix="/api",
    tags=["Product Management"]
)


def get_product_service(db: Session):

    product_repository = ProductRepository(db)

    category_repository = CategoryRepository(db)

    return ProductService(
        product_repository,
        category_repository
    )


# -------------------------
# CATEGORY ENDPOINTS
# -------------------------

@router.post(
    "/categories",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
def create_category(
    request: CategoryCreate,
    db: Session = Depends(get_db)
):

    repository = CategoryRepository(db)

    existing_category = repository.get_by_name(
        request.name
    )

    if existing_category:

        raise HTTPException(
            status_code=409,
            detail="Category already exists."
        )

    return repository.create(
        request.model_dump()
    )


@router.get(
    "/categories",
    response_model=list[CategoryResponse]
)
def get_categories(
    db: Session = Depends(get_db)
):

    repository = CategoryRepository(db)

    return repository.get_all()


# -------------------------
# PRODUCT ENDPOINTS
# -------------------------

@router.post(
    "/products",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    request: ProductCreate,
    db: Session = Depends(get_db)
):

    service = get_product_service(db)

    try:

        return service.create_product(
            request.model_dump()
        )

    except DuplicatesSKUError as error:

        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    except CategoryNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


@router.get(
    "/products",
    response_model=list[ProductResponse]
)
def get_products(
    db: Session = Depends(get_db)
):

    service = get_product_service(db)

    return service.get_all_products()


@router.get(
    "/products/{product_id}",
    response_model=ProductResponse
)
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    service = get_product_service(db)

    try:

        return service.get_product(product_id)

    except ProductNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )


@router.patch(
    "/products/{product_id}",
    response_model=ProductResponse
)
def update_product(
    product_id: int,
    request: ProductUpdate,
    db: Session = Depends(get_db)
):

    service = get_product_service(db)

    try:

        return service.update_product(
            product_id,
            request.model_dump(exclude_unset=True)
        )

    except ProductNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except CategoryNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except ValueError as error:

        raise HTTPException(
            status_code=422,
            detail=str(error)
        )


@router.delete(
    "/products/{product_id}",
    response_model=ProductResponse
)
def deactivate_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    service = get_product_service(db)

    try:

        return service.deactivate_product(product_id)

    except ProductNotFoundError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )
