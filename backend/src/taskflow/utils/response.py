from typing import Any

from taskflow.schemas.response import APIResponse

def success_response(result: Any):
    return APIResponse(
        result = result,
        error = None
    )