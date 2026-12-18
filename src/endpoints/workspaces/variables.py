"""
Module for /workspaces/.../vars endpoints
"""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from loguru import logger

from dependencies import get_terraform_connector
from lib import TerraformConnector
from schemas import WorkspaceVariableAttributesCreate, WorkspaceVariableAttributesUpdate
from utils import generate_json_response

router = APIRouter(prefix="/{workspace_id}/vars")


@router.get("/")
def fetch_workspace_variables(
    workspace_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Fetch Terraform workspace variables
    """
    logger.info(f"Request workspace variable information: '{workspace_id}'")
    resp = tfe_connector.list_workspace_variables(workspace_id)
    logger.debug(f"response (wkspace variable info): '{resp}'")
    return generate_json_response(resp)


@router.post("/")
def create_workspace_variable(
    workspace_id: str,
    workspace_variable: WorkspaceVariableAttributesCreate,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Create a Terraform workspace variable
    """
    logger.info(f"Request workspace variable creation: wks_id:'{workspace_id}' var:'{workspace_variable}'")
    resp = tfe_connector.create_workspace_variable(
        workspace_id=workspace_id,
        workspace_variable=workspace_variable
    )
    logger.debug(f"response (wkspace variable creation): '{resp}'")
    return generate_json_response(resp)


@router.delete("/{variable_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workspace_variable(
    workspace_id: str,
    variable_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Delete a Terraform workspace variable
    """
    logger.info(f"Request workspace variable deletion: wks_id:'{workspace_id}' var:'{variable_id}'")
    resp = tfe_connector.delete_workspace_variable(
        workspace_id=workspace_id,
        variable_id=variable_id
    )
    logger.debug(f"response status_code : '{resp.status_code}'")
    if resp.status_code == 204:
        return
    logger.debug(f"response (wkspace variable deletion): '{resp}'")
    return generate_json_response(resp)

@router.patch("/{variable_id}")
def update_workspace_variable(
    workspace_id: str,
    variable_id: str,
    workspace_variable: WorkspaceVariableAttributesUpdate,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Update a Terraform workspace variable
    """
    logger.info(f"Request workspace variable updating: wks_id:'{workspace_id}' var:'{variable_id}'")
    resp = tfe_connector.update_workspace_variable(
        workspace_id=workspace_id,
        variable_id=variable_id,
        **workspace_variable.model_dump(exclude_none=True)
    )
    logger.debug(f"response (wkspace variable update): '{resp}'")
    return generate_json_response(resp)
