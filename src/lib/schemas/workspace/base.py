"""
Module for the base Pydantic schema for Terraform workspaces
"""

from pydantic import Field
from typing import Literal, Optional

from lib.schemas.workspace.attributes import WorkspaceDescription, WorkspaceName
from lib.schemas.base import TerraformAttributesDates, TerraformTypeBase


class WorkspaceType(TerraformTypeBase):
    """
    Schema model describing only the "type" attribute of a workspace
    payload or response. Its value is always "workspaces".
    """
    type: Literal["workspaces"] = Field(exclude=True)  # Must be "workspaces"


class WorkspaceAttributesCommon(
    WorkspaceDescription,
    WorkspaceName,
    TerraformAttributesDates
):
    """
    Schema model describing a Terraform workspace attributes :
        - created_at : date of creation of the workspace
        - description : description of the workspace
        - locked : locked status of the workspace
        - name : name of the workspace
        - update_at: date of last update of the workspace
    """
    locked: Optional[bool] = Field(
        description="Locked status of the workspace",
        default=None
    )
