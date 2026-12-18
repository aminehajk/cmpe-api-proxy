"""
Test module of /terraform/configuration-versions endpoints
"""
import json
from fastapi import status


def test_get_configuration_version(
    faker,
    mock_tfe_connector_get_configuration_version,
    client
):
    configuration_version_id = faker.word()

    response = client.get(
        f"/terraform/configuration-versions/{configuration_version_id}"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")
    assert "attributes" in data.get("data")

