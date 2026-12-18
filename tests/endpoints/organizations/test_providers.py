"""
Test module of /terraform/organizations/.../providers endpoints
"""
import json
from fastapi import status


def test_fetch_providers(
    faker,
    mock_tfe_connector_list_registry_providers,
    client
):
    organization_name = faker.word()
    response = client.get(
        f"/terraform/organizations/{organization_name}/providers"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    for d in data.get("data"):
        assert "id" in d
        assert "attributes" in d
