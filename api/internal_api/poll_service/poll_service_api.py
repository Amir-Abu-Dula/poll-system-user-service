import httpx
from fastapi import HTTPException, status

from database import config


async def delete_answers_by_user_id(user_id: int) -> None:
    url: str = f"{config.POLL_SERVICE_BASE_URL}/answer/user/{user_id}"

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.delete(url)
    except httpx.RequestError:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Poll service is unavailable, user was not deleted"
        )

    if response.status_code != status.HTTP_204_NO_CONTENT:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Unexpected response from the poll service, user was not deleted"
        )