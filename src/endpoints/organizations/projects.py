"""
Module for /organizations projects related endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import (
    get_terraform_connector,
    PaginationParameters,
    QParameter,
)
from lib import TerraformConnector
from lib.schemas import (
    ProjectAttributesCommon
)
from utils import generate_json_response


router = APIRouter(prefix="/{organization_name}/projects")


@router.get("/")
def fetch_projects(
    organization_name: str,
    q: QParameter,
    pagination_parameters: PaginationParameters,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Fetch Terraform projects
    """
    logger.info(f"Request organization project list: '{organization_name}'")
    terraform_response = tfe_connector.list_projects(
        organization_name=organization_name,
        q=q,
        **pagination_parameters
    )
    logger.debug(f"response (org project list): '{terraform_response}'")
    return generate_json_response(terraform_response)


@router.post("/")
def create_project(
    organization_name: str,
    project: ProjectAttributesCommon,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Create a Terraform project
    """
    logger.info(f"Request organization project creation: org:'{organization_name}' prj name:'{project.name}'")
    terraform_response = tfe_connector.create_project(
        organization_name=organization_name,
        **project.model_dump(exclude_none=True)
    )
    logger.debug(f"response (org project creation): '{terraform_response}'")
    return generate_json_response(terraform_response)
