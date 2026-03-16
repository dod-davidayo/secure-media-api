from pydantic import BaseModel

class ImageBase(BaseModel):
    id: int
    image_path: str

    class Config:
        from_attributes = True  # Pydantic v2 (orm_mode equivalent)