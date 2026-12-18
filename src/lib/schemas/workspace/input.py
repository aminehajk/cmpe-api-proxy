"""
Module for the Pydantic schema for Terraform workspaces used as input / payload
"""

from pydantic import Field, BaseModel
from typing import Literal, Optional

from lib.schemas.workspace.base import (
    WorkspaceDescription,
    WorkspaceName,
    WorkspaceType
)


class WorkspaceAttributesInput(WorkspaceDescription, WorkspaceName):
    """
    Schema model describing a Terraform workspace attributes, for input :
        - name : name of the project
        - description: description of the project
    """
    pass


class ProjectRelationshipData(BaseModel):
    type: Literal["projects"]
    id: str


class ProjectRelationship(BaseModel):
    data: ProjectRelationshipData


class Relationship(BaseModel):
    project: ProjectRelationship


class WorkspaceInput(WorkspaceType):
    """
    Schema model describing a Terraform project with attributes, mainly for
    creation and update :
        - type : "projects"
        - attributes : attributes of the project
    """
    attributes: WorkspaceAttributesInput = Field(
        description="Attributes of the project"
    )
    relationships: Optional[Relationship] = None


class CreateWorkspaceInput(WorkspaceAttributesInput):
    """
    Schema model describing a Terraform workspace attributes
    to create a workspace in a specific project :
        - name : name of the project
        - description: description of the project
        - tfe_project_id: Terraform project id where to create the workspace
    """
    tfe_project_id: str = Field(
        description="project id where to create the workspace"
    )