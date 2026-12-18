"""
Test module of /terraform/organizations/.../projects endpoints
"""
import json
from fastapi import status


def test_create_project(
    faker,
    mock_tfe_connector_create_project,
    client
):
    organization_name = faker.word()
    name = faker.word()
    description = faker.sentence()

    response = client.post(
        f"/terraform/organizations/{organization_name}/projects",
        json={
            "name": name,
            "description": description
        }
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")
    assert "attributes" in data.get("data")


def test_fetch_projects(
    faker,
    mock_tfe_connector_list_projects,
    client
):
    organization_name = faker.word()
    response = client.get(
        f"/terraform/organizations/{organization_name}/projects"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    for d in data.get("data"):
        assert "id" in d
