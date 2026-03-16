from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.users import UserUpdateBio, UserResponse
from app.auth.auth import get_current_user
from app.crypto.crypto_utils  import encrypt_data, decrypt_data

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserResponse)
def get_profile(
    current_user: User = Depends(get_current_user)
):
    
    # Decrypt bio before returning
    decrypted_bio = None

    if current_user.encrypted_bio:
        decrypted_bio = decrypt_data(current_user.encrypted_bio)

    return{
            "id": current_user.id,
            "email": current_user.email,
            "bio": decrypted_bio,
            "created_at": current_user.created_at
        }

@router.put("/me/bio")
def update_bio(
    payload: UserUpdateBio,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Encrypt bio before saving
    encrypted = encrypt_data(payload.bio)

    current_user.encrypted_bio = encrypted

    db.commit()
    db.refresh(current_user)

    return {"message": "Bio updated successfully"}