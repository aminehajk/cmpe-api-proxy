"""
Module of Terraform related Pydantic schema adapted for the application usage
"""
from schemas.variable import (
    WorkspaceVariableAttributesCreate,
    WorkspaceVariableAttributesUpdate
)


__all__ = [
    "WorkspaceVariableAttributesCreate",
    "WorkspaceVariableAttributesUpdate"
]
