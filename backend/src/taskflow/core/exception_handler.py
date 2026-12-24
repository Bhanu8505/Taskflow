from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

import logging

from taskflow.schemas.response import APIResponse, ErrorDetail

logger = logging.getLogger(__name__)

async def http_exception_handler(request: Request, exc: HTTPException):
    response = APIResponse(
        result=None,
        error = ErrorDetail(
            code = f"HTTP_{exc.status_code}",
            message=str(exc.detail)
        )
    )

    return JSONResponse(
        status_code=exc.status_code,
        content=response.model_dump()
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    response = APIResponse(
        result = None,
        error = ErrorDetail(
            code="VALIDATION_ERROR",
            message=str(exc.errors())
        )
    )

    return JSONResponse(
        status_code=422,
        content = response.model_dump()
    )

async def generic_exception_handler(request: Request, exc: Exception):
    logger.exception("Unexpected error occured", exc_info=exc)

    response = APIResponse(
        result = None,
        error = ErrorDetail(
            code="INTERNAL_SERVER_ERROR",
            message="Unexpected Error Occured"
        )
    )

    return JSONResponse(
        status_code=500,
        content = response.model_dump()
    )