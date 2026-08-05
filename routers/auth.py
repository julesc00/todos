from fastapi import APIRouter, HTTPException


router = APIRouter()


@router.get(path="/")
async def get_user():
    return {"user": "authenticated"}
