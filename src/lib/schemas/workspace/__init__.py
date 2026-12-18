"""
Module for the Pydantic schema for Terraform workspaces
"""

from lib.schemas.workspace.input import (
    WorkspaceAttributesInput,
    WorkspaceInput,
    CreateWorkspaceInput
)


__all__ = [
    "WorkspaceAttributesInput",
    "WorkspaceInput",
    "CreateWorkspaceInput"
]
