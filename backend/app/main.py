from fastapi import FastAPI
from app.routes import course, module, question, analytics, generation, assignment, diagnostic
from app.db import engine
from app.models import Base

app = FastAPI()

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(course.router, prefix="/courses")
app.include_router(module.router, prefix="/modules")
app.include_router(question.router, prefix="/questions")
app.include_router(analytics.router, prefix="/analytics")
app.include_router(generation.router, prefix="/ai")
app.include_router(assignment.router, prefix="/assignments")
app.include_router(diagnostic.router, prefix="/diagnostic")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)