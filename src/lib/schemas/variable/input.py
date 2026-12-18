"""
Module for the Pydantic schema for Terraform workspace variables
used as input / payload
"""

from pydantic import Field
from typing import Literal, Optional

from lib.schemas.base import TerraformIdBase
from lib.schemas.variable.base import (
    KEY_REGEX,
    WorkspaceVariableAttributesCommon,
    WorkspaceVariableType
)


class WorkspaceVariableAttributesInput(WorkspaceVariableAttributesCommon):
    """
    Schema model describing a Terraform workspace variable attributes used for
    input or payload:
        - category: boolean indicator, whether the variable is a Terraform or
        environment variable
        - description : description of the variable
        - hcl : boolean indicator of the variable hcl status
        - key : key of the variable
        - sensitive : boolean indicator of sensitivity of the variable
        - value : value of the variable
    """
    category: Optional[Literal["terraform", "env"]] = Field(  # type: ignore[assignment]
        description="Whether this is a Terraform or environment variable.",
        default=None
    )
    description: Optional[str] = Field(
        description="Description of the workspace variable",
        default=None
    )
    hcl: Optional[bool] = Field(  # type: ignore[assignment]
        description="Boolean indicator of the workspace variable hcl status",
        default=None
    )
    key: Optional[str] = Field(  # type: ignore[assignment]
        description="Key of the workspace variable",
        pattern=KEY_REGEX,
        default=None
    )
    sensitive: Optional[bool] = Field(  # type: ignore[assignment]
        description="Boolean indicator of sensitivity of the workspace variable",
        default=None
    )
    value: Optional[str] = Field(
        description="Value of the workspace variable",
        default=None
    )


class WorkspaceVariableInputCreate(WorkspaceVariableType):
    """
    Schema model describing a Terraform workspace variable with attributes :
        - id : id of the workspace variable
        - type : "vars"
        - attributes : attributes of the workspace variable
    """
    attributes: WorkspaceVariableAttributesCommon = Field(
        description="Attributes of the workspace variable"
    )


class WorkspaceVariableInputPatch(TerraformIdBase, WorkspaceVariableType):
    """
    Schema model describing a Terraform workspace variable with attributes :
        - id : id of the workspace variable
        - type : "vars"
        - attributes : attributes of the workspace variable, each internal
        attribute is optional
    """
    attributes: WorkspaceVariableAttributesInput = Field(
        description="Attributes of the workspace variable"
    )
