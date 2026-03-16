from pwdlib import PasswordHash

password_hasher = PasswordHash.recommended()  # uses bcrypt by default, or argon2 if preferred

def hash_password(password: str) -> str:
    return password_hasher.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hasher.verify(plain, hashed)