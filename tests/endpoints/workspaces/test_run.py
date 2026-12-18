"""
Test module of /terraform/workspaces/.../runs endpoints
"""
import json
from fastapi import status


def test_fetch_runs(
    faker,
    mock_tfe_connector_list_runs,
    client
):
    workspace_id = faker.word()

    response = client.get(
        f"/terraform/workspaces/{workspace_id}/runs"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    for d in data.get("data"):
        assert "id" in d
        assert "attributes" in d
