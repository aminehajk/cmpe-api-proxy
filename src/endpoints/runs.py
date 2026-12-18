"""
Module for /runs endpoints
"""

from fastapi import APIRouter, Depends, status, Body
from fastapi.responses import JSONResponse
from typing import Optional
from loguru import logger

from dependencies import get_terraform_connector
from lib import TerraformConnector
from lib.schemas import CancelRunRequest, CreateRunRequest, CreateDestroyRunRequest, ApplyRunRequest
from utils import generate_json_response

router = APIRouter(prefix="/runs")


@router.post("/{run_id}/apply", status_code=status.HTTP_202_ACCEPTED)
def apply_run(
    run_id: str,
    apply_request: Optional[ApplyRunRequest] = Body(default=None),
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Apply a Terraform run
    """
    comment = apply_request.comment if apply_request else None
    
    logger.info(f"Request run apply: '{run_id}'")
    logger.info(f"Comment sent: '{comment}'")
    
    resp = tfe_connector.apply_run(run_id=run_id, comment=comment)
    
    logger.debug(f"response.code: '{resp.status_code}'")
    if resp.status_code == 202:
        return JSONResponse(
            content={"message": f"Request to apply run {run_id} accepted."},
            status_code=status.HTTP_202_ACCEPTED
        )
    logger.debug(f"response (run applied): '{resp}'")
    return generate_json_response(resp)


@router.post("/{run_id}/cancel", status_code=status.HTTP_202_ACCEPTED)
def cancel_run(
    run_id: str,
    cancel_request: CancelRunRequest,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Cancel / Interrupt a run
    """
    logger.info(f"Request run cancel: '{run_id}'")
    resp = tfe_connector.cancel_run(run_id=run_id, comment=cancel_request.comment)
    logger.debug(f"response.code: '{resp.status_code}'")
    if resp.status_code == 202:
        return JSONResponse(
            content={"message": f"Request to cancel run {run_id} accepted."},
            status_code=status.HTTP_202_ACCEPTED
        )
    logger.debug(f"response (run canceled): '{resp}'")
    return generate_json_response(resp)


@router.get("/{run_id}")
def get_run(
    run_id: str,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Get a Terraform run
    """
    logger.info(f"Request run details: '{run_id}'")
    resp = tfe_connector.get_run_details(run_id)
    logger.debug(f"response (run information): '{resp}'")
    return generate_json_response(resp)


@router.post("/create")
def create_run(
    payload: CreateRunRequest,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Create a run
    """
    logger.info(f"Request run creation")
    terraform_response = tfe_connector.create_run(
        **payload.model_dump(exclude_none=True)
    )
    logger.debug(f"response (run created): '{terraform_response}'")
    return generate_json_response(terraform_response)


@router.post("/destroy")
def create_destroy_run(
    workspace: CreateDestroyRunRequest,
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Create the destroy run
    """
    logger.info(f"Request run destroy: ")
    terraform_response = tfe_connector.create_destroy_run(
        workspace.workspace_id
    )
    logger.debug(f"response (run destroyed): '{terraform_response}'")
    return generate_json_response(terraform_response)