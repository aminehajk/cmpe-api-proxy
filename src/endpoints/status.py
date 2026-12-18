"""
Endpoints for api health check
"""

import logging
from typing import Literal

from fastapi import APIRouter, Request, status
from pydantic import BaseModel

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/status")

class StatusResponse(BaseModel):
    status: Literal["OK", "KO"]
    version: str

@router.get("/", response_model=StatusResponse, status_code=status.HTTP_200_OK)
def get_status(request: Request):
    """
    Ping and check the availability of the API.
    No further health check is done, for more please use the other endpoints.
    """
    return {"status": "OK", "version":request.app.version}


# @router.get("/health_check", status_code=status.HTTP_200_OK)
# def get_health_check(
#         tfe_connector: TerraformConnector = Depends(get_terraform_connector)
# ):
#     """
#     Test health and check availability of every dependencies of the application :\n
#     - Terraform\n
#     """
#     # TFE Check
#     terraform_status = True
#     try:
#         get_terraform_status(tfe_connector)
#     except Exception as e:
#         logger.warning(str(e))
#         terraform_status = False

#     return {
#         "terraform": "OK" if terraform_status else "KO",
#     }


# @router.get("/terraform", response_model=Dict[str, StatusResponse], status_code=status.HTTP_200_OK)
# def get_terraform_status(
#         tfe_connector: TerraformConnector = Depends(get_terraform_connector)
#     ):
#     """
#     Check the availability of all Terraform apis
#     """
#     terraform_status = {}

#     resp = tfe_connector.get_account_details()

#     return terraform_status

