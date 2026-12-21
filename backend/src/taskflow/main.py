from fastapi import FastAPI

from taskflow.routers import health, user

app = FastAPI(title="TaskFlow", description="Project and Task Management System", version="1.0.0")

app.include_router(health.router)
app.include_router(user.router)

@app.get("/")
async def root():
    return {"message":"Hello Fastapi"}

