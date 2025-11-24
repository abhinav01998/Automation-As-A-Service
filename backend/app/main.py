from fastapi import FastAPI
from app.api.v1 import auth, workflows

app = FastAPI(title="Automation-as-a-Service")

app.include_router(auth.router, prefix="/api/v1/auth")
app.include_router(workflows.router, prefix="/api/v1/workflows")
