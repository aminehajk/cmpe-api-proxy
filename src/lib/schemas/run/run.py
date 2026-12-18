"""
Module for the Pydantic schema for Terraform run 
"""

from pydantic import BaseModel, Field
from typing import Optional


class Comment(BaseModel):
    """
    Schema model describing a Terraform run action comment :
        - comment: cancel raison for exemple    
    """
    comment: Optional[str] = Field(
        default=None,
        description="Optional explanation to decribe a run action"
    )
    

class CancelRunRequest(Comment):
    """
    Schema model describing a Terraform run cancel :
        - comment: cancel raison for exemple
    """
    pass


class ApplyRunRequest(Comment):
    """
    Schema model describing a Terraform run apply :
        - comment: cancel raison for exemple
    """
    pass


class CreateDestroyRunRequest(BaseModel):
    """
    Schema model describing a Terraform run apply :
        - workspace_id: cancel raison for exemple
    """
    workspace_id: str = Field(
        description="workspace id on which create a destroy run"
    )
    

class CreateRunRequest(BaseModel):
    """
    Schema model describing a Terraform run apply :
        - workspace_id: cancel raison for exemple
    """
    workspace_id: str = Field(
        description="workspace id on which create a run"
    )
    configuration_version_id: str = Field(
        description="id of the configuration version to run"
    )