"""
Module for defining config related dependencies
"""
from typing import Generator

from config import get_terraform_settings
from config.settings import TerraformSettings


def get_tf_settings() -> Generator[TerraformSettings, None, None]:
    yield get_terraform_settings()