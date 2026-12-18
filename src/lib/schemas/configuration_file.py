"""
Module for the Pydantic schema for Terraform configuration file 
"""

from pydantic import BaseModel, Field


class ConfigurationUploadURL(BaseModel):
    """
    Schema model describing a Terraform configuration file :
        - upload_url: upload url of the configuration file     
    """
    upload_url: str = Field(
        description="upload url of the configuration file"
    )
    