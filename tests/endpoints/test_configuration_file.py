"""
Test module of /terraform/configuration_file/upload endpoints
"""
from fastapi import status


def test_upload_configuration_file_missing_fields_returns_422(
    client
):
    response = client.put(
        "/terraform/configuration_file/upload/"
    )
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_upload_configuration_file_multipart_ok(
    faker,
    mock_tfe_connector_upload_configuration_file,
    client
):
    upload_url = faker.url()

    files = {
        "archive": ("config.tar.gz", b"dummy-bytes", "application/gzip"),
    }
    data = {
        "upload_url": upload_url
    }

    response = client.put(
        "/terraform/configuration_file/upload/",
        data=data,
        files=files
    )

    assert response.status_code == status.HTTP_202_ACCEPTED
    mock_tfe_connector_upload_configuration_file.assert_called_once()