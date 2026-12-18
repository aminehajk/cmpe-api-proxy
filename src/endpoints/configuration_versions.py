"""
Module for /configuration-versions endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import get_terraform_connector
from lib import TerraformConnector
from utils import generate_json_response

router = APIRouter(prefix="/configuration-versions")


@router.get("/{configuration_version_id}")
def get_configuration_version(
    configuration_version_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Get a Terraform workspace.
    """
    logger.info(f"Request configuration-versions information: '{configuration_version_id}'")
    resp = tfe_connector.get_configuration_version(configuration_version_id)
    logger.debug(f"response (configuration-versions information): '{resp}'")
    return generate_json_response(resp)