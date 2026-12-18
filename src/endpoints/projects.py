"""
Module for /projects endpoints
"""

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from loguru import logger

from dependencies import get_terraform_connector
from lib.schemas import ProjectAttributesInput
from lib import TerraformConnector
from utils import generate_json_response

router = APIRouter(prefix="/projects")


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Delete a Terraform project
    """
    resp = tfe_connector.delete_project(project_id=project_id)
    logger.debug(f"response.code: '{resp.status_code}'")
    if resp.status_code == 204:
        return
    logger.debug(f"response (project deleted): '{resp}'")
    return generate_json_response(resp)


@router.get("/{project_id}")
def get_project(
    project_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Get a Terraform project.
    """
    logger.info(f"Request project updating: prj-id:'{project_id}'")
    resp = tfe_connector.get_project(project_id)
    logger.debug(f"response (project information): '{resp}'")
    return generate_json_response(resp)


@router.patch("/{project_id}")
def update_project(
    project_id: str,
    project: ProjectAttributesInput,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Update a Terraform project.
    """
    logger.info(f"Request project updating: prj-id:'{project_id}' prj-name:'{project.name}'")
    resp = tfe_connector.update_project(project_id, **project.model_dump(exclude_none=True))
    logger.debug(f"response (project updated): '{resp}'")
    return generate_json_response(resp)
