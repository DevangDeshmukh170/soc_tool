from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.routes import router
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="Threat Intelligence Feed Integrator", description="A mini Threat Intelligence Platform for SOC use")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)