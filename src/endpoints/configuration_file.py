"""
Module for /configuration_file/upload endpoints
"""

import json
from fastapi import APIRouter, Depends, status, UploadFile, File, Form
from fastapi.responses import JSONResponse
from loguru import logger

from dependencies import get_terraform_connector
from lib import TerraformConnector
from utils import generate_json_response
from lib.schemas import ConfigurationUploadURL

router = APIRouter(prefix="/configuration_file/upload")

@router.put("/", status_code=status.HTTP_202_ACCEPTED)
async def upload_configuration_file(
    upload_url: str = Form(...),
    archive: UploadFile = File(...),
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Update the configuration file
    """
    logger.info("upload_configuration_file: upload_url={} filename={} content-type={}",upload_url,archive.filename,archive.content_type)

    content = await archive.read()
    logger.info("upload_configuration_file: archive_size {} bytes",len(content))
    resp = tfe_connector.upload_configuration_file(
        upload_url=upload_url,
        archive=content,
     #   headers=headers,
     #   ignore_root_url=True
    )
    logger.debug(f"response.code: '{resp.status_code}'")
    if resp.status_code == 202:
        return JSONResponse(content={}, status_code=status.HTTP_202_ACCEPTED)

    logger.debug(f"response (configuration_file updated): '{resp}'")
    return generate_json_response(resp)
