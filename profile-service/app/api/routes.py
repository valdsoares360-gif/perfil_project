from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
import shutil
import os
import uuid

from app.core.database import get_db
from app.schemas.profile_schema import ProfileCreate, ProfileResponse
from app.crud.profile_crud import create_profile, get_profiles, update_photo

router = APIRouter()


@router.post("/profiles", response_model=ProfileResponse)
async def criar(profile: ProfileCreate, db: AsyncSession = Depends(get_db)):
    return await create_profile(db, profile.user_id, profile.bio)


@router.get("/profiles", response_model=list[ProfileResponse])
async def listar(db: AsyncSession = Depends(get_db)):
    return await get_profiles(db)


# 🔥 upload de imagem
@router.post("/profiles/{profile_id}/upload")
async def upload(profile_id: int, file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    
    ext = file.filename.split(".")[-1]
    filename = f"{uuid.uuid4()}.{ext}"
    path = f"uploads/{filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    url = f"/uploads/{filename}"

    await update_photo(db, profile_id, url)

    return {"foto_url": url}