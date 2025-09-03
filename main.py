from fastapi import FastAPI, Header, HTTPException, Response, status
from fastapi.responses import HTMLResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.exception_handlers import http_exception_handler
from pydantic import BaseModel
from datetime import datetime
from typing import List

app = FastAPI()

@app.get("/ping")
def ping():
    return Response(content="pong", media_type="text/plain", status_code=200)