"""
Module for the Pydantic schema from Terraform entities
"""

from lib.schemas.base import TerraformRequestBase

from lib.schemas.configuration_file import ConfigurationUploadURL
from lib.schemas.run.run import (
    CancelRunRequest,
    ApplyRunRequest,
    CreateDestroyRunRequest,
    CreateRunRequest
)

from lib.schemas.project import (
    ProjectAttributesCommon,
    ProjectAttributesInput,
    ProjectCreate,
    ProjectUpdate
)
from lib.schemas.variable import (
    WorkspaceVariableAttributesInput,
    WorkspaceVariableInputCreate,
    WorkspaceVariableInputPatch
)
from lib.schemas.workspace import (
    WorkspaceAttributesInput,
    WorkspaceInput,
    CreateWorkspaceInput
)


__all__ = [
    "ProjectAttributesCommon",
    "ProjectAttributesInput",
    "ProjectCreate",
    "ProjectUpdate",
    "TerraformRequestBase",
    "WorkspaceAttributesInput",
    "WorkspaceInput",
    "CreateWorkspaceInput",
    "WorkspaceVariableAttributesInput",
    "WorkspaceVariableInputCreate",
    "WorkspaceVariableInputPatch",
    "CancelRunRequest",
    "ApplyRunRequest",
    "CreateDestroyRunRequest",
    "CreateRunRequest",
    "ConfigurationUploadURL"
]
