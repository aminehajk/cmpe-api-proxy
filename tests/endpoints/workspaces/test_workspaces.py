"""
Test module of /terraform/workspaces endpoints
"""
from fastapi import status


def test_get_workspace(
    faker,
    mock_tfe_connector_show_workspace,
    client
):
    workspace_id = faker.word()

    response = client.get(
        f"/terraform/workspaces/{workspace_id}"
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
    workspace_id = faker.word()
    name = faker.word()
    description = faker.sentence()

    response = client.put(
        f"/terraform/workspaces/{workspace_id}",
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
