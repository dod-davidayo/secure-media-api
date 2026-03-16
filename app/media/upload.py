# the purpose is to handle image upload logic

import os
import uuid
import base64
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session


from app.database import get_db
from app.models.image import  Image
from app.models.user import User
from app.auth.auth import get_current_user
from app.crypto.crypto_utils import encrypt_data, decrypt_data




router = APIRouter(prefix="/media", tags=["Media"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok = True)

@router.post("/upload", status_code=status.HTTP_201_CREATED)
def upload_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    
    #validate file type
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, 
                            detail="Invalid file type. Only JPEG and PNG are allowed.")
    
    # Generate unique filename
    file_extension = os.path.splitext(file.filename)[-1]
    filename = f"{uuid.uuid4()}.{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    # Read file type
    file_bytes = file.file.read()

    # Save File to disk
    with open(file_path, "wb") as buffer:
        buffer.write(file_bytes)

    # Convert image bytes -> Base64 for DB storage
    base64_string = base64.b64encode(file_bytes).decode("utf-8")

    # Encrypt Base64 string (optional, for extra security)
    encrypted_string  = encrypt_data(base64_string)

    # Store metadata + Base64 in DB
    image_record = Image(
        user_id = current_user.id,
        image_path = file_path,
        base64_data = base64_string,
        encrypted_data = encrypted_string
    )

    db.add(image_record)
    db.commit()
    db.refresh(image_record)    


    return {"message": "Image uploaded successfully", "image_id": image_record.id}


@router.get("/{image_id}/base64")
def get_image_base64(
    image_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)

):
    
    # Fetch image record from DB
    image_record = db.query(Image).filter(Image.id == image_id).first()

    if not image_record:
        raise HTTPException(status_code=404, detail="Image not found")
    
    # Ownership check -> only owner can access it 
    if image_record.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this image")
    
    return {"image_id": image_id, "base64_data": image_record.base64_data}

@router.get("/{image_id}/encrypted")
def get_encrypted_image(
    image_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    image = db.query(Image).filter(Image.id == image_id).first()

    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    
    # Ownership check -> only owner can access it 
    if image.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only owner can access this image")
    
    if not image.encrypted_data:
        raise HTTPException(status_code=404, detail="Encrypted data not found for this image")  
    
    decrypted = decrypt_data(image.encrypted_data)

    return {"image_id": image_id, "decrypted_base64_data": decrypted}





    
    
    