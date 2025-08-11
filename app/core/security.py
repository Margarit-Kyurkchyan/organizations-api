from fastapi import Header, HTTPException, status

from app.core.config import settings


async def api_key_guard(x_api_key: str = Header()):
    if x_api_key is None or x_api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )
    return True
