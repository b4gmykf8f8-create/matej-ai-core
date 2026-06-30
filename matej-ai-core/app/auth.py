from fastapi import Header, HTTPException
from config import NAS_ASSISTANT_TOKEN

def verify_token(authorization: str | None = Header(default=None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Chybí Authorization header")

    expected = f"Bearer {NAS_ASSISTANT_TOKEN}"

    if authorization != expected:
        raise HTTPException(status_code=403, detail="Neplatný token")

    return True
