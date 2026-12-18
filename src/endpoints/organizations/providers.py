"""
Module for /terraform/organizations providers related endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import (
    get_terraform_connector,
    PaginationParameters,
    QParameter
)
from lib import TerraformConnector

from utils import generate_json_response


router = APIRouter(prefix="/{organization_name}/providers")


@router.get("/")
def fetch_providers(
    organization_name: str,
    q: QParameter,
    pagination_parameters: PaginationParameters,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Fetch Terraform registry providers for an organization.
    """
    logger.info(f"Request organizations providers list: '{organization_name}'")
    terraform_response = tfe_connector.list_registry_providers(
        organization_name=organization_name,
        q=q,
        **pagination_parameters
    )
    logger.debug(f"response (org providers list): '{terraform_response}'")
    return generate_json_response(terraform_response)
