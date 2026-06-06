from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter(tags=["pages"])


@router.get("/")
async def get_index():
    return FileResponse("app/static/index.html")
