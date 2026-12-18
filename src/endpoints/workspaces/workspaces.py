"""
Module for /workspaces endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import get_terraform_connector
from lib.schemas import WorkspaceAttributesInput
from lib import TerraformConnector
from utils import generate_json_response


router = APIRouter()


@router.get("/{workspace_id}")
def get_workspace(
    workspace_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Get a Terraform workspace.
    """
    logger.info(f"Request workspace information: '{workspace_id}'")
    resp = tfe_connector.show_workspace(workspace_id=workspace_id)
    logger.debug(f"response (wks information): '{resp}'")
    return generate_json_response(resp)


@router.put("/{workspace_id}")
def update_workspace(
    workspace_id: str,
    workspace: WorkspaceAttributesInput,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Update a Terraform Workspace.
    """
    logger.info(f"Request workspace update: '{workspace_id}'")
    resp = tfe_connector.update_workspace(
        workspace_id=workspace_id,
        **workspace.model_dump(exclude_none=True)
    )
    logger.debug(f"response (wks update): '{resp}'")
    return generate_json_response(resp)
