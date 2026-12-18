"""
Test module of /terraform/projects endpoints
"""
import json
from fastapi import status


def test_delete_project(
    faker,
    mock_tfe_connector_delete_project,
    client
):
    project_id = faker.word()

    response = client.delete(
        f"/terraform/projects/{project_id}"
    )
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert not response.content


def test_get_project(
    faker,
    mock_tfe_connector_get_project,
    client
):
    project_id = faker.word()
    response = client.get(
        f"/terraform/projects/{project_id}"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")


def test_update_project(
    faker,
    mock_tfe_connector_update_project,
    client
):
    project_id = faker.word()
    name = faker.random_element(elements=["apple", "banana", "cherry"])
    description = faker.sentence()

    response = client.patch(
        f"/terraform/projects/{project_id}",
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
