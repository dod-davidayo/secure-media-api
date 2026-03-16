from cryptography.fernet import Fernet
from app.core.config import FERNET_KEY

# Initialize Fernet
fernet = Fernet(FERNET_KEY)


def encrypt_data(data: str) -> str:
    """
    Encrypts plain text string.
    Returns encrypted data as string (safe for DB storage).
    """
    encrypted: bytes = fernet.encrypt(data.encode())  # str -> bytes
    return encrypted.decode()  # bytes -> str


def decrypt_data(encrypted_data: str) -> str:
    """
    Decrypts encrypted string.
    Returns original plain text string.
    """
    decrypted: bytes = fernet.decrypt(encrypted_data.encode())  # str -> bytes
    return decrypted.decode()  # bytes -> str
