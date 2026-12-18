"""
Module for the Pydantic schema for Terraform projects used as input / payload
"""

from pydantic import Field
from typing import Optional

from lib.schemas.project.base import (
    NAME_REGEX,
    ProjectAttributesCommon,
    ProjectType
)


class ProjectAttributesInput(ProjectAttributesCommon):
    """
    Schema model describing a Terraform project attributes, with each
    attribute optional :
        - name : name of the project
        - description: description of the project
    """
    name: Optional[str] = Field(  # type: ignore[assignment]
        description="Name of the project",
        min_length=3,
        max_length=40,
        pattern=NAME_REGEX,
        default=None
    )


class ProjectCreate(ProjectType):
    """
    Schema model describing a Terraform project with attributes :
        - type : "projects"
        - attributes : attributes of the project
    """
    attributes: ProjectAttributesCommon = Field(
        description="Attributes of the project"
    )


class ProjectUpdate(ProjectType):
    """
    Schema model describing a Terraform project with attributes, mainly for
    update :
        - type : "projects"
        - attributes : attributes to upgrade of the project
    """
    attributes: ProjectAttributesInput = Field(
        description="Attributes of the project"
    )
