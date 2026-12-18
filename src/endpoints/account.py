"""
Module for /runs endpoints
"""

from fastapi import APIRouter, Depends
from loguru import logger

from dependencies import get_terraform_connector
from lib import TerraformConnector
from utils import generate_json_response

router = APIRouter(prefix="/account/details")

@router.get("/")
def get_account_details(
    tfe_connector: TerraformConnector = Depends(get_terraform_connector)
):
    """
    Get the account details
    """
    logger.info(f"Request account information ")
    resp = tfe_connector.get_account_details()
    logger.debug(f"response (account information): '{resp}'")
    return generate_json_response(resp)
