from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError

from taskflow.routers import health, user, login
from taskflow.core.exception_handler import http_exception_handler, validation_exception_handler, generic_exception_handler

app = FastAPI(title="TaskFlow", description="Project and Task Management System", version="1.0.0")

app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

app.include_router(health.router)
app.include_router(user.router)
app.include_router(login.router)

@app.get("/")
async def root():
    return {"message":"Hello Fastapi"}

