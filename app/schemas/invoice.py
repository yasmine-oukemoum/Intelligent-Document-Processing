
from datetime import date
from decimal import Decimal
from pydantic import BaseModel


class LineItem(BaseModel):
    description: str
    quantity: int
    unit_price: Decimal
    line_total: Decimal


class Invoice(BaseModel):
    invoice_number: str
    supplier: str
    date: date
    currency: str
    subtotal: Decimal
    tax: Decimal
    total: Decimal
    line_items: list[LineItem]
