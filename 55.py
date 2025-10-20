from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, validator
import time
import re

app_DAAC = FastAPI()

@app_DAAC.middleware("http")
async def middleware_DAAC(request: Request, call_next):
    start_DAAC = time.time()
    response_DAAC = await call_next(request)
    process_DAAC = time.time() - start_DAAC
    response_DAAC.headers["X-Process-Time-DAAC"] = str(process_DAAC)
    print(f"Request to {request.url.path} processed in {process_DAAC:.4f} seconds")
    return response_DAAC

class UserDAAC(BaseModel):
    username_DAAC: str = Field(..., min_length=3, max_length=20, regex="^[a-zA-Z0-9_]+$")
    email_DAAC: str = Field(..., example="user@example.com")
    age_DAAC: int = Field(..., gt=0, le=120)
    password_DAAC: str = Field(..., min_length=8)

    @validator('email_DAAC')
    def validate_email_DAAC(cls, v):
        if not re.match(r"[^@]+@[^@]+\.com$", v):
            raise ValueError('Email must have a .com domain')
        return v

@app_DAAC.post("/users_DAAC/", response_model=UserDAAC)
async def create_user_DAAC(user_DAAC: UserDAAC):
    return user_DAAC

@app_DAAC.exception_handler(Exception)
async def validation_exception_DAAC(request: Request, exc: Exception):
    return JSONResponse(
        status_code=422,
        content={"detail": str(exc)}
    )
