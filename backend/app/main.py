from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.upload import router as upload_router

app = FastAPI(
    title="ContentSense AI"
)

app.include_router(
    auth_router
)

app.include_router(
    upload_router
)


@app.get("/")
def home():

    return {
        "message": "ContentSense AI Backend Running"
    }