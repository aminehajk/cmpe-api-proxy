"""
Module for the Pydantic schema for Terraform projects
"""

from lib.schemas.project.base import ProjectAttributesCommon
from lib.schemas.project.input import ProjectAttributesInput, ProjectCreate, ProjectUpdate

__all__ = [
    "ProjectAttributesCommon",
    "ProjectAttributesInput",
    "ProjectCreate",
    "ProjectUpdate"
]
