from fastapi import FastAPI

from src.pager.api.webhook import router


app = FastAPI(
    title="Pager",
)


@app.get("/health")
async def health() -> dict:
    return {
        "status": "ok",
    }


app.include_router(router)