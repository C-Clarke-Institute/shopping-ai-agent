from datetime import datetime

from sqlalchemy import String, Text, DECIMAL, Numeric, ForeignKey, Boolean, DateTime, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.category import Category


class Product(Base):

    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint(
            "price > 0",
            name="check_product_price_positive"
        ),
        CheckConstraint(
            "stock_quantity >= 0" ,
            name="check_product_stock_non_negative"
        ),
    )


    id : Mapped[int] = mapped_column(primary_key=True, index=True)
    name : Mapped[str] = mapped_column(String(150), nullable=False)
    sku : Mapped[str] = mapped_column(String(50),unique=True, index=True,
                                      nullable=False)
    description : Mapped[str | None] = mapped_column(Text,nullable=True)
    price : Mapped[DECIMAL] = mapped_column(Numeric(10,2),
                                            nullable=False)

    stock_quantity: Mapped[int] = mapped_column(nullable=False, default=0)
    category_id : Mapped[int] = mapped_column(
        ForeignKey("categories.id"), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow),
    category : Mapped["Category"] = relationship(back_populates="products")

