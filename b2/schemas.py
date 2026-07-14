from pydantic import BaseModel


class UserProfileCreate(BaseModel):
    full_name: str
    phone: str
    address: str | None = None
