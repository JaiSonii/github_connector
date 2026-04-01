from fastapi import FastAPI
from src.api import login, action
from src.connector import connector
from src.logger import setup_logger
from loguru import logger

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logger()
    logger.info("Starting up...")
    await connector.init()
    yield
    logger.info("Shutting down...")
    await connector.close_session()

def create_app():   
    app = FastAPI(debug=True, lifespan=lifespan)
    app.include_router(login.router)
    app.include_router(action.router)

    return app