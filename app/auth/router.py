from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from .utils import create_access_token, verify_password, hash_password

router = APIRouter(prefix="/auth", tags=["Autenticación"])

# Contraseña de acceso: italia2026
hashed_pass = hash_password("italia2026")
USER_DB = {"admin@nexus.com": {"hashed_password": hashed_pass}}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = USER_DB.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Usuario o contraseña incorrectos"
        )
    
    token = create_access_token(data={"sub": form_data.username})
    return {"access_token": token, "token_type": "bearer"}