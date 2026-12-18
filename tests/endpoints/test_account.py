import json
from fastapi import status


def test_get_account_details(
    faker,
    mock_tfe_connector_get_account_details,
    client
):
    configuration_version_id = faker.word()

    response = client.get(
        f"/terraform/account/details"
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data
    assert "id" in data.get("data")
    assert "attributes" in data.get("data")