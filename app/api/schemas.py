from pydantic import BaseModel, constr, condecimal, validator
from typing import Optional

CurrencyCode = constr(min_length=3, max_length=3)

class RateResponse(BaseModel):
    base: CurrencyCode
    target: CurrencyCode
    rate: float

class ConvertRequest(BaseModel):
    base: CurrencyCode
    target: CurrencyCode
    amount: condecimal(gt=0)

    @validator('base', 'target')
    def upper_codes(cls, v):
        return v.upper()

class ConvertResponse(BaseModel):
    base: CurrencyCode
    target: CurrencyCode
    amount: float
    converted: float
    rate: float

class ErrorResponse(BaseModel):
    detail: str
