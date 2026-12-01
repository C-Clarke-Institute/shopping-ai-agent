from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class OrderCreate(BaseModel):

    customer_id: int = Field(gt=0)

    total_amount: Decimal = Field(gt=0)

    estimated_delivery: datetime | None = None


class OrderStatusUpdate(BaseModel):

    status: Literal[
        "PROCESSING",
        "SHIPPED",
        "DELIVERED",
        "CANCELLED"
    ]


class OrderResponse(BaseModel):

    id: int

    order_number: str

    customer_id: int

    status: str

    total_amount: Decimal

    created_at: datetime

    estimated_delivery: datetime | None

    model_config = ConfigDict(from_attributes=True)


