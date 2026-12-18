"""
Main module of the application
"""
import os
from starlette.exceptions import HTTPException as StartletteHTTPException

from fastapi import FastAPI, requests
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.responses import JSONResponse

from endpoints import router
from middleware import catch_exception, handle_validation_error
from loguru import logger


app = FastAPI(
    title="cmpe-proxy",
    description="cmpe proxy for terraform communications",
    version=os.getenv("EI_CICD_IMAGE_TAG", "0.0.0-local"),
    root_path="/api",
    # docs_url=None,
    # redoc_url=None,
)

# Mount the static files
app.mount("/static", StaticFiles(directory="src/static"), name="static")

# Define swagger static files
@app.get("/docs", include_in_schema=False)
def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url="/openapi.json",
        title="Custom Swagger UI",
        swagger_js_url="/static/swagger-ui-bundle.js",
        swagger_css_url="/static/swagger-ui.css",
    )

@app.exception_handler(StartletteHTTPException)
async def startlette_http_exception_handler(request, exc: StartletteHTTPException):
    logger.error(f"{exc.status_code} {request.method} {request.url.path} detail={exc.detail} content-type={request.headers.get("content-type")}")
    return JSONResponse(status_code=exc.status_code,content={"detail":exc.detail})

# Define the origins that are allowed for CORS
origins = [
    "https://cmpe-t-3p30.apps.ssit-0it11c-000.cloud.cm-cic.fr",
    "https://cmpe-r-cmpe.apps.ssit-0it11c-000.cloud.cm-cic.fr",
]

# Add the CORS middleware with the specified origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow the specified origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Allow all HTTP headers
)

app.middleware("http")(catch_exception)

app.exception_handler(RequestValidationError)(handle_validation_error)

app.include_router(router)
