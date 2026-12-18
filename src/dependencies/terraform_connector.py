from fastapi import Depends
from typing import Annotated, Generator

from config.settings import TerraformSettings
from dependencies.config import get_tf_settings
from lib import TerraformConnector


def get_terraform_connector(
    terraform_settings: Annotated[TerraformSettings, Depends(get_tf_settings)]
) -> Generator[TerraformConnector, None, None]:
    yield TerraformConnector(
        api_token=terraform_settings.API_TOKEN,  # type: ignore[arg-type]
        url=terraform_settings.URL  # type: ignore[arg-type]
    )