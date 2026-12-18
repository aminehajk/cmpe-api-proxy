"""
Test module of the getters for the app configurations / settings
"""
from config.getter import get_terraform_settings


def test_get_terraform_settings(
    clear_get_settings_cache,
    terraform_token,
    terraform_url
):
    terraform_settings = get_terraform_settings()

    assert terraform_settings.URL == terraform_url
    assert terraform_settings.API_TOKEN == terraform_token