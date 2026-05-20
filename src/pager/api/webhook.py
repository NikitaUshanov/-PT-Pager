from fastapi import APIRouter
from pydantic import BaseModel

from src.pager.services.slack import send_message

router = APIRouter()


class SendMessageRequest(BaseModel):
    message: str


@router.post("/aircall")
async def send(
    payload: SendMessageRequest,
) -> dict:
    await send_message(
        ":alert: Incident status updated on AirCall\nFor more information check [link](https://status.aircall.com/)"
    )

    return {
        "status": "success",
    }