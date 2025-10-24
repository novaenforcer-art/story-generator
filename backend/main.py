from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from routers import story, job, auth
from db.database import create_tables

create_tables()

app = FastAPI(
    title="story generator API",
    description="An API to generate stories based on user prompts.",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(story.router, prefix=settings.API_PREFIX)
app.include_router(job.router, prefix=settings.API_PREFIX)
app.include_router(auth.router, prefix=settings.API_PREFIX)

if __name__ == "__main__":
    import uvicorn
import utils.transport
import utils.session
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

