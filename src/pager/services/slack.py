import httpx

from typing import ClassVar

from src.pager.core.config import settings
from src.pager.core.logger import logger


class SlackClient:

    API_URL: ClassVar[str] = "https://slack.com/api/chat.postMessage"

    def __init__(self, bot_token: str) -> None:
        self._bot_token = bot_token
        self._headers = {
            "Authorization": f"Bearer {self._bot_token}",
            "Content-Type": "application/json",
        }

    async def send_message(self, message: str, channel_id: str) -> dict:
        payload = {
            "channel": channel_id,
            "text": message,
        }

        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.post(
                url=self.API_URL,
                headers=self._headers,
                json=payload,
            )

        response.raise_for_status()

        data = response.json()

        if not data["ok"]:
            logger.error(
                "Slack API error",
                response=data,
            )
            raise RuntimeError(data)

        logger.info(
            "Message sent to Slack",
            channel_id=channel_id,
        )

        return data