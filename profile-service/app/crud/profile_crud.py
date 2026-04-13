from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.profile_model import Profile


async def create_profile(db: AsyncSession, user_id: int, bio: str | None):
    profile = Profile(user_id=user_id, bio=bio)
    db.add(profile)
    await db.commit()
    await db.refresh(profile)
    return profile


async def get_profiles(db: AsyncSession):
    result = await db.execute(select(Profile))
    return result.scalars().all()


async def update_photo(db: AsyncSession, profile_id: int, foto: str):
    result = await db.execute(select(Profile).where(Profile.id == profile_id))
    profile = result.scalar_one_or_none()

    if profile:
        profile.foto = foto
        await db.commit()
        await db.refresh(profile)

    return profile