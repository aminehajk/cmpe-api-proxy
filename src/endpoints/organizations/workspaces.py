"""
Module for /organizations workspaces related endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import (
    get_terraform_connector,
    PaginationParameters
)
from lib import TerraformConnector
from lib.schemas import WorkspaceAttributesInput, CreateWorkspaceInput

from utils import generate_json_response


router = APIRouter(
    prefix="/{organization_name}/workspaces"
)


@router.get("/")
def fetch_workspaces(
    organization_name: str,
    pagination_parameters: PaginationParameters,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Fetch Terraform workspaces.
    """
    logger.info(f"Request workspace list: org'{organization_name}'")
    terraform_response = tfe_connector.list_workspaces(
        organization_name,
        **pagination_parameters
    )
    logger.debug(f"Resopnse (workspace list): '{terraform_response}'")
    return generate_json_response(terraform_response)


@router.post("/")
def create_workspace(
    organization_name: str,
    workspace_input: CreateWorkspaceInput,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Create a Terraform workspace.
    """
    logger.info(f"Request workspace creation: '{workspace_input}'")       
    workspace_attrs=WorkspaceAttributesInput(name=workspace_input.name,description=workspace_input.description)
    resp = tfe_connector.create_workspace(
        organization_name,
        workspace_input.tfe_project_id,
        workspace_attrs
    )
    logger.debug(f"Resopnse (workspace creation): '{resp}'")
    return generate_json_response(resp)


@router.get("/{workspace_name}")
def get_workspace(
    organization_name: str,
    workspace_name: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Get a Terraform workspace.
    """
    logger.info(f"Request information about workspace: '{workspace_name}'")
    resp = tfe_connector.show_workspace(organization_name=organization_name, workspace_name=workspace_name)
    logger.debug(f"response (information about workspace): '{resp}'") 
    return generate_json_response(resp)


@router.put("/{workspace_name}")
def update_workspace(
    organization_name: str,
    workspace_name: str,
    workspace: WorkspaceAttributesInput,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Update a Terraform workspace.
    """
    logger.info(f"Request updating workspace: wks:'{workspace_name}' org:'{organization_name}'")
    resp = tfe_connector.update_workspace(
        organization_name, workspace_name,
        **workspace.model_dump(exclude_none=True)
    )
    logger.debug(f"response (information about workspace): '{resp}'")
    return generate_json_response(resp)