"""
Module for /organizations endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import (
    get_terraform_connector,
    PaginationParameters,
    QParameter,
    QEmailParameter,
    QNameParameter
)
from lib import TerraformConnector
from utils import generate_json_response


router = APIRouter()


@router.get("/")
def fetch_organizations(
    q: QParameter,
    q_email: QEmailParameter,
    q_name: QNameParameter,
    pagination_parameters: PaginationParameters,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Fetch Terraform organizations.
    """
    logger.info(f"Request organizations list")
    resp = tfe_connector.list_organizations(
        q=q,
        q_email=q_email,
        q_name=q_name,
        **pagination_parameters
    )
    logger.debug(f"response (org list): '{resp}'")
    return generate_json_response(resp)


@router.get("/{organization_name}")
def get_organization(
    organization_name: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Get a Terraform organization.
    """
    logger.info(f"Request organizations information: '{organization_name}'")
    resp = tfe_connector.get_organization(organization_name)
    logger.debug(f"response (org information): '{resp}'")
    return generate_json_response(resp)
