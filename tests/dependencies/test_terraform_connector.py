
"""
Test module for connectors related dependencies
"""
from dependencies.terraform_connector import get_terraform_connector
from lib import TerraformConnector


def test_get_terraform_connector(terraform_settings):
    terraform_connector = get_terraform_connector(
        terraform_settings=terraform_settings
    )
    assert isinstance(next(terraform_connector), TerraformConnector)
