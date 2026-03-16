# the purpose of this is for creating database for uploading images using orm tool


from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base

class Image(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)

    # Owner of the image
    user_id = Column(Integer, ForeignKey("users.id"), nullable = False)

    # Path to Stored image
    image_path = Column(String, nullable=True)

    # Store Base64 encoded image (large text -> use Text)
    base64_data = Column(Text, nullable=True)
    
     # encrypted base64 data (optional, for extra security)
    encrypted_data = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default = func.now())

   



