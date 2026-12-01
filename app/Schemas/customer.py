from datetime import datetime

from pydantic import ConfigDict, BaseModel, Field, EmailStr


class CustomerCreate(BaseModel):

    full_name: str = Field(
        min_length=3,
        max_length=120
    )

    email: EmailStr

    phone: str | None = Field(
        default=None,
        max_length=20
    )


class CustomerResponse(BaseModel):

    id: int
    full_name: str
    email: str
    phone: str | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
