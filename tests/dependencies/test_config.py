"""
Test module for TerraformSettings related dependencies
"""
from config.settings import TerraformSettings
from dependencies.config import get_tf_settings


def test_get_tf_settings():
    terraform_settings_getter = get_tf_settings()
    assert isinstance(
        next(terraform_settings_getter),
        TerraformSettings
    )