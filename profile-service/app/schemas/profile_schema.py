from pydantic import BaseModel

class ProfileCreate(BaseModel):
    user_id: int
    bio: str | None = None


class ProfileResponse(BaseModel):
    id: int
    user_id: int
    bio: str | None
    foto: str | None

    class Config:
        from_attributes = True