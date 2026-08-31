from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from backend.app.config import settings
from backend.app.api import routes_interview, routes_eval, routes_analytics

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Agentic AI Avatar Interview & Case Sparring Copilot"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes_interview.router, prefix=f"{settings.API_PREFIX}/interview", tags=["Interview"])
app.include_router(routes_eval.router, prefix=f"{settings.API_PREFIX}/eval", tags=["Evaluation"])
app.include_router(routes_analytics.router, prefix=f"{settings.API_PREFIX}/analytics", tags=["Analytics"])

frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "frontend")
if os.path.exists(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
