
"""
Test module of /terraform/organizations endpoints
"""

from fastapi import status 
import json

from h11 import Data

def test_fetch_organizations(
    faker,
    mock_tfe_connector_list_organizations,
    client
):
    response = client.get(
        f"/terraform/organizations/"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    for d in data.get("data"):
        assert "id" in d


def test_get_organization(
    faker,
    mock_tfe_connector_get_organization,
    client
):
    name = faker.word()
    response = client.get(
        f"/terraform/organizations/{name}"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")
