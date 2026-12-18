"""
Base module for the Pydantic schema for Terraform workspace variables
"""

from pydantic import BaseModel, Field
from typing import Literal, Optional

from lib.schemas.base import TerraformTypeBase


# Key must begin with a letter or underscore and can only contain letters, numbers or underscores
# No hyphen
KEY_REGEX = r"^([a-zA-Z]|\d|_)+$"


class WorkspaceVariableType(TerraformTypeBase):
    """
    Schema model describing only the "type" attribute of a workspace variable
    payload or response. Its value is always "vars".
    """
    type: Literal["vars"] = Field(exclude=True)  # Must be "vars"


class WorkspaceVariableAttributesCommon(BaseModel):
    """
    Schema model describing a Terraform workspace variable attributes :
        - category: boolean indicator, whether the variable is a Terraform or
        environment variable
        - description : description of the variable
        - hcl : boolean indicator of the variable hcl status
        - key : key of the variable
        - sensitive : boolean indicator of sensitivity of the variable
        - value : value of the variable
    """
    category: Literal["terraform", "env"] = Field(
        description="Whether this is a Terraform or environment variable."
    )
    description: Optional[str] = Field(
        description="Description of the workspace variable"
    )
    hcl: bool = Field(
        description="Boolean indicator of the workspace variable hcl status",
        default=False
    )
    key: str = Field(
        description="Key of the workspace variable",
        pattern=KEY_REGEX
    )
    sensitive: bool = Field(
        description="Boolean indicator of sensitivity of the workspace variable",
        default=False
    )
    value: Optional[str] = Field(
        description="Value of the workspace variable",
        default=""
    )
