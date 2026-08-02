from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from routes import users
from core.exceptions import global_exception_handler


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(
    tittle = "FastApi Application",
    version = "1.0.0"
)

logger.info("Application Starting...")

app.add_exception_handler(Exception, global_exception_handler)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)

@app.get("/")
def root():
    return {"message": "Application Running"}

@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }

@app.get("/version")
def version():
    return {
        "version": "1.0.0"
    }