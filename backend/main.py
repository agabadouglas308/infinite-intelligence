from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routers.actions import router as actions_router
from backend.routers.agents import router as agents_router
from backend.routers.approvals import router as approvals_router
from backend.routers.execution import router as execution_router
from backend.routers.audit import router as audit_router
from backend.routers.dashboard import router as dashboard_router
from backend.routers.auth import router as auth_router

app = FastAPI(
    title="Infinite Intelligence",
    description="Autonomous AI Agent Governance Platform",
    version="0.1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(actions_router)
app.include_router(agents_router)
app.include_router(approvals_router)
app.include_router(execution_router)
app.include_router(audit_router)
app.include_router(dashboard_router)
app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "name": "Infinite Intelligence",
        "status": "online",
        "version": "0.1.0",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
    }