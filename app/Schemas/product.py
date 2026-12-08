from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict


class CategoryCreate(BaseModel):

    name : str = Field(min_length=2, max_length=100)
    description : str | None = None

class CategoryResponse(BaseModel):

    id:int
    name : str
    description : str | None
    model_config = ConfigDict(from_attributes=True)

class ProductCreate(BaseModel):

    name: str = Field(min_length=2, max_length=150)
    sku : str = Field(min_length=2,max_length=50)
    description : str | None = None
    price : Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    stock_quantity : int = Field(ge=0)
    category_id : int = Field(gt=0)

class ProductUpdate(BaseModel):

    name: str | None = Field(default=None,min_length=2, max_length=150)
    description: str | None = None
    price: Decimal | None = Field(default=None, gt=0, max_digits=10,
                                  decimal_places=2)
    stock_quantity: int| None  = Field(default=None, ge=0)
    category_id: int | None = Field(default=None, gt=0)

class ProductResponse(BaseModel):

    id : int
    name : str
    sku : str
    description : str | None
    price : Decimal
    stock_quantity : int
    category_id : int
    is_active: bool
    created_at : datetime

    model_config = ConfigDict(from_attributes=True)

