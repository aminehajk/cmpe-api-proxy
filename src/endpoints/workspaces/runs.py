"""
Module for /workspaces/.../runs endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import get_terraform_connector, PaginationParameters
from lib import TerraformConnector
from utils import generate_json_response


router = APIRouter(prefix="/{workspace_id}/runs")


@router.get("/")
def fetch_runs(
    workspace_id: str,
    pagination_parameters: PaginationParameters,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Fetch Terraform workspace runs
    """
    logger.info(f"Request workspace runs list: '{workspace_id}'")
    terraform_response = tfe_connector.list_runs(
        workspace_id,
        **pagination_parameters
    )
    logger.debug(f"response (runs list): '{terraform_response}'")
    return generate_json_response(terraform_response)
