# this us used to start FastAPI and test db connection
# create tables if they don't exist & register router

from fastapi import FastAPI
from app.database import engine, Base
from app.auth.auth import router as auth_router
from app.media.upload import router as media_router
from app.auth.protected import router as protected_router
from app.users.users import router as users_router
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Secure User Management & Media API",
    description="A secure API for managing users and media files," \
    " built with FastAPI and PostgreSQLAlchemy.",
    version="1.0.0",
)


app.include_router(auth_router)
app.include_router(protected_router)
app.include_router(media_router)
app.include_router(users_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# test route
@app.get("/")
def read_root():
    return {"Project: Secure User Management & Media API"}
