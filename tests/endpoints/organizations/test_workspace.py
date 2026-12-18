"""
Test module of /terraform/organizations/.../workspaces endpoints
"""
import json
from fastapi import status


def test_create_workspace(
    faker,
    mock_tfe_connector_create_workspace,
    client
):
    organization_name = faker.word()
    workspace_name = faker.word()
    description = faker.sentence()
    tfe_project_id = faker.word()
    
    payload = {
        "name": workspace_name,
        "description": description,
        "tfe_project_id": tfe_project_id
    }
    
    response = client.post(
        f"/terraform/organizations/{organization_name}/workspaces",
        json=payload
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")
    assert "attributes" in data.get("data")
    mock_tfe_connector_create_workspace.assert_called_once()


def test_fetch_workspaces(
    faker,
    mock_tfe_connector_list_workspaces,
    client
):
    organization_name = faker.word()
    response = client.get(
        f"/terraform/organizations/{organization_name}/workspaces"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    for d in data.get("data"):
        assert "id" in d
        assert "attributes" in d


def test_get_workspace(
    faker,
    mock_tfe_connector_show_workspace,
    client
):
    organization_name = faker.word()
    workspace_name = faker.word()
    response = client.get(
        f"/terraform/organizations/{organization_name}/workspaces/{workspace_name}"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")
    assert "attributes" in data.get("data")


def test_update_workspace(
    faker,
    mock_tfe_connector_update_workspace,
    client
):
    organization_name = faker.word()
    workspace_name = faker.word()
    name = faker.word()
    description = faker.sentence()

    response = client.put(
        f"/terraform/organizations/{organization_name}/workspaces/{workspace_name}",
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
    mock_tfe_connector_update_workspace.assert_called_once()
