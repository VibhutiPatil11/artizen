from passlib.context import CryptContext
from flask_jwt_extended import create_access_token, get_jwt_identity
from datetime import timedelta

# Use pbkdf2_sha256 for better compatibility on Windows
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    return pwd_context.verify(password, password_hash)


def create_tokens(identity: dict):
    access = create_access_token(identity=identity, expires_delta=timedelta(days=7))
    return {"access_token": access}
