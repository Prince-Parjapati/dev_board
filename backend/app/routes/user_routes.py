from fastapi import APIRouter, HTTPException
from app.models import User
from app.auth import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/register")
async def register(username: str, email: str, password: str):
    existing = await User.get_or_none(email=email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = hash_password(password)
    user = await User.create(username=username, email=email, password_hash=hashed)
    return {"message": "User registered", "id": user.id}

@router.post("/login")
async def login(email: str, password: str):
    user = await User.get_or_none(email=email)
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token}
