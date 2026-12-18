"""
Module of definition of TerraformSettings, used for the reading
of Terraform settings values
"""
from pydantic import BaseModel
from typing import Optional


class TerraformSettings(BaseModel):
    URL: Optional[str]
    API_TOKEN: Optional[str]
