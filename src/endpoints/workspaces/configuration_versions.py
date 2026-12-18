"""
Module for /workspaces/.../configuration-versions endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import get_terraform_connector, PaginationParameters
from lib import TerraformConnector
from utils import generate_json_response


router = APIRouter(prefix="/{workspace_id}/configuration-versions")


@router.get("/")
def fetch_configuration_versions(
    workspace_id: str,
    pagination_parameters: PaginationParameters,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Fetch Terraform workspace configuration versions
    """
    logger.info(f"Request configuration version: '{workspace_id}'")       
    terraform_response = tfe_connector.list_configuration_versions(
        workspace_id,
        **pagination_parameters
    )
    logger.debug(f"TFE response (configuration versions): '{terraform_response}'")       
    return generate_json_response(terraform_response)


@router.post("/")
def create_configuration_version(
    workspace_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Create a configuration version
    """
    logger.info(f"Request configuration version creation: '{workspace_id}'")
    resp = tfe_connector.create_configuration_version(
        workspace_id
    )
    logger.debug(f"Response after configuration version creation: '{resp}'")
    return generate_json_response(resp)