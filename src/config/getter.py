"""
Module getter for the various settings of the application
"""

from functools import lru_cache
from os import getenv
from pathlib import Path

from config.settings import (
    TerraformSettings
)


@lru_cache
def get_terraform_settings() -> TerraformSettings:
    """
    Load a env variables used for terraform settings of the application
    :return: a TerraformSettings
    """
    terraform_token = getenv("TERRAFORM_TOKEN", "")
    terraform_url = getenv("TERRAFORM_URL", "")

    return TerraformSettings(
        URL=terraform_url,
        API_TOKEN=terraform_token
    )  # type: ignore


