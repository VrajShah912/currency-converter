import httpx
from typing import Dict, Any, Optional
from ..core.config import settings
from ..core.cache import TTLCache

cache = TTLCache(ttl_seconds=settings.CACHE_TTL_SECONDS)

async def fetch_currencies() -> Dict[str, Any]:
    cached = cache.get('currencies')
    if cached:
        return cached

    url = f"{settings.API_BASE_URL}currencies?apikey={settings.API_KEY}"
    async with httpx.AsyncClient(timeout=10.0) as client:
        r = await client.get(url)
        r.raise_for_status()
        data = r.json().get('data', {})
    currencies = {k: {'id': k, 'currencyName': v.get('name'), 'currencySymbol': v.get('symbol', '')} for k,v in data.items()}
    cache.set('currencies', currencies)
    return currencies

async def get_rate(base: str, target: str) -> Optional[float]:
    key = f"rate:{base}_{target}"
    cached = cache.get(key)
    if cached is not None:
        return cached

    url = f"{settings.API_BASE_URL}latest?apikey={settings.API_KEY}&base_currency={base}&currencies={target}"
    async with httpx.AsyncClient(timeout=10.0) as client:
        r = await client.get(url)
        r.raise_for_status()
        data = r.json().get('data', {})
    rate = data.get(target)
    if rate is None:
        return None
    cache.set(key, rate)
    return rate
