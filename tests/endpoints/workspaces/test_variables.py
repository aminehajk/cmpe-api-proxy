"""
Test module of /terraform/workspaces/.../vars endpoints
"""
import json
from fastapi import status


def test_create_workspace_variable(
    faker,
    mock_tfe_connector_create_workspace_variable,
    client
):
    workspace_id = faker.word()
    service = faker.word()
    name = faker.word()
    description = faker.sentence()
    hcl = faker.boolean()
    sensitive = faker.boolean()
    value = faker.word()

    response = client.post(
        f"/terraform/workspaces/{workspace_id}/vars",
        json={
            "service": service,
            "name": name,
            "description": description,
            "hcl": hcl,
            "sensitive": sensitive,
            "value": value
        }
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")
    assert "attributes" in data.get("data")


def test_delete_workspace_variable(
    faker,
    mock_tfe_connector_delete_workspace_variable,
    client
):
    workspace_id = faker.word()
    variable_id = faker.word()

    response = client.delete(
        f"/terraform/workspaces/{workspace_id}/vars/{variable_id}"
    )
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert not response.content


def test_fetch_workspace_variables(
    faker,
    mock_tfe_connector_list_workspace_variables,
    client
):
    workspace_id = faker.word()

    response = client.get(
        f"/terraform/workspaces/{workspace_id}/vars"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    for d in data.get("data"):
        assert "id" in d
        assert "attributes" in d
