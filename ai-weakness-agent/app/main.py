from fastapi import FastAPI
from app.api.routes import students, assessments, analysis, reports
from app.core.config import settings
from app.core.logger import configure_logging
from app.db.base import Base
from app.db.session import engine

configure_logging()

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(students.router, prefix=settings.API_PREFIX)
app.include_router(assessments.router, prefix=settings.API_PREFIX)
app.include_router(analysis.router, prefix=settings.API_PREFIX)
app.include_router(reports.router, prefix=settings.API_PREFIX)


@app.get("/")
def root():
    return {
        "message": "AI Weakness Agent is running",
        "docs": "/docs",
        "version": settings.APP_VERSION,
    }