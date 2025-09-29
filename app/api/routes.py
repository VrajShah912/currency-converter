from fastapi import APIRouter, HTTPException, status
from ..api.schemas import ConvertRequest, ConvertResponse, RateResponse
from .services import fetch_currencies, get_rate

router = APIRouter()

@router.get('/currencies')
async def currencies():
    data = await fetch_currencies()
    return {"currencies": list(data.values())}

@router.get('/rate/{base}/{target}', response_model=RateResponse)
async def rate(base: str, target: str):
    base = base.upper(); target = target.upper()
    r = await get_rate(base, target)
    if r is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Rate not found / invalid currency codes")
    return {"base": base, "target": target, "rate": r}

@router.post('/convert', response_model=ConvertResponse)
async def convert(payload: ConvertRequest):
    r = await get_rate(payload.base, payload.target)
    if r is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid currency codes or rate not available")
    converted = float(payload.amount) * r
    return {"base": payload.base, "target": payload.target, "amount": float(payload.amount), "converted": converted, "rate": r}
