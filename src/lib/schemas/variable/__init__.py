"""
Module for the Pydantic schema for Terraform workspace variables
"""

from lib.schemas.variable.input import (
    WorkspaceVariableAttributesInput,
    WorkspaceVariableInputCreate,
    WorkspaceVariableInputPatch
)


__all__ = [
    "WorkspaceVariableAttributesInput",
    "WorkspaceVariableInputCreate",
    "WorkspaceVariableInputPatch"
]
