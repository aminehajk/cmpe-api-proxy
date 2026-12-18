"""
Module of TerraformConnector related fixtures
"""
from requests.models import Response
import json
from fastapi import status
from pytest import fixture
from typing import List


from lib import TerraformConnector



def create_mock_response(
    json_dict: dict = {},
    status_code: int = status.HTTP_200_OK,
    content_type: str = "application/json"
) -> Response:
    """
    Create a mock Response object for testing.

    :param json_dict: The JSON-serializable data to include in the response body.
    :param status_code: The HTTP status code of the response (default: 200).
    :param content_type: The Content-Type header of the response (default: "application/json").
    :return: A mock Response object.
    """
    mock_response = Response()
    mock_response.status_code = status_code
    mock_response._content = json.dumps(json_dict).encode("utf-8")
    mock_response.headers["Content-Type"] = content_type
    return mock_response


@fixture
def terraform_connector(faker, init_env_file) -> TerraformConnector:
    yield TerraformConnector(
        url=faker.url(),
        api_token=faker.sha256()
    )


@fixture
def mock_tfe_connector_apply_run(mocker):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.apply_run",
        return_value=create_mock_response(status_code=status.HTTP_202_ACCEPTED)
    )
    yield func


@fixture
def mock_tfe_connector_cancel_run(mocker):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.cancel_run",
        return_value=create_mock_response(status_code=status.HTTP_202_ACCEPTED)
    )
    yield func


@fixture
def mock_tfe_connector_create_destroy_run(mocker, tfe_run_details_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.create_destroy_run",
        return_value=create_mock_response(tfe_run_details_json)
    )
    yield func


@fixture
def mock_tfe_connector_create_configuration_version(mocker, tfe_configuration_version_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.create_configuration_version",
        return_value=create_mock_response(tfe_configuration_version_json)
    )
    yield func


@fixture
def mock_tfe_connector_create_project(mocker, tfe_project_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.create_project",
        return_value=create_mock_response(tfe_project_json)
    )
    yield func


@fixture
def mock_tfe_connector_create_run(mocker, tfe_run_details_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.create_run",
        return_value=create_mock_response(tfe_run_details_json)
    )
    yield func


@fixture
def mock_tfe_connector_create_workspace(mocker, tfe_workspace_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.create_workspace",
        return_value=create_mock_response(tfe_workspace_json)
    )
    yield func


@fixture
def mock_tfe_connector_create_workspace_variable(mocker, tfe_workspace_variable_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.create_workspace_variable",
        return_value=create_mock_response(tfe_workspace_variable_json)
    )
    yield func


@fixture
def mock_tfe_connector_delete_project(mocker):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.delete_project",
        return_value=create_mock_response(status_code=status.HTTP_204_NO_CONTENT)
    )
    yield func


@fixture
def mock_tfe_connector_delete_workspace_variable(mocker):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.delete_workspace_variable",
        return_value=create_mock_response(status_code=status.HTTP_204_NO_CONTENT)
    )
    yield func


@fixture
def mock_tfe_connector_get_account_details(mocker, tfe_account_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.get_account_details",
        return_value=create_mock_response(tfe_account_json)
    )
    yield func


@fixture
def mock_tfe_connector_get_configuration_version(mocker, tfe_configuration_version_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.get_configuration_version",
        return_value=create_mock_response(tfe_configuration_version_json)
    )
    yield func


@fixture
def mock_tfe_connector_get_organization(mocker, tfe_organization_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.get_organization",
        return_value=create_mock_response(tfe_organization_json)
    )
    yield func


@fixture
def mock_tfe_connector_get_project(mocker, tfe_project_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.get_project",
        return_value=create_mock_response(tfe_project_json)
    )
    yield func


@fixture
def mock_tfe_connector_get_run_details(mocker, tfe_run_details_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.get_run_details",
        return_value=create_mock_response(tfe_run_details_json)
    )
    yield func


@fixture
def mock_tfe_connector_get_workspace_lock_status(mocker, faker):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.get_workspace_lock_status",
        return_value=faker.boolean()
    )
    yield func


@fixture
def mock_tfe_connector_list_configuration_versions(mocker, tfe_configuration_versions_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.list_configuration_versions",
        return_value=create_mock_response(tfe_configuration_versions_json)
    )
    yield func


@fixture
def mock_tfe_connector_list_organizations(mocker, tfe_organizations_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.list_organizations",
        return_value=create_mock_response(tfe_organizations_json)
    )
    yield func


@fixture
def mock_tfe_connector_list_projects(mocker, tfe_projects_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.list_projects",
        return_value=create_mock_response(tfe_projects_json)
    )
    yield func


@fixture
def mock_tfe_connector_list_registry_providers(mocker, tfe_providers_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.list_registry_providers",
        return_value=create_mock_response(tfe_providers_json)
    )
    yield func


@fixture
def mock_tfe_connector_list_runs(mocker, tfe_runs_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.list_runs",
        return_value=create_mock_response(tfe_runs_json)
    )
    yield func


@fixture
def mock_tfe_connector_list_workspaces(mocker, tfe_workspaces_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.list_workspaces",
        return_value=create_mock_response(tfe_workspaces_json)
    )
    yield func


@fixture
def mock_tfe_connector_list_workspace_variables(
    mocker,
    faker,
    tfe_workspace_variables_json,
):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.list_workspace_variables",
        return_value=create_mock_response(tfe_workspace_variables_json)
    )
    yield func


@fixture
def mock_tfe_connector_show_workspace(mocker, faker, tfe_workspace_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.show_workspace",
        return_value=create_mock_response(tfe_workspace_json)
    )
    yield func


@fixture
def mock_tfe_connector_update_project(mocker, tfe_project_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.update_project",
        return_value=create_mock_response(tfe_project_json)
    )
    yield func


@fixture
def mock_tfe_connector_update_workspace(mocker, tfe_workspace_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.update_workspace",
        return_value=create_mock_response(tfe_workspace_json)
    )
    yield func


@fixture
def mock_tfe_connector_update_workspace_variable(mocker, tfe_workspace_variable_json):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.update_workspace_variable",
        return_value=create_mock_response(tfe_workspace_variable_json)
    )
    yield func


@fixture
def mock_tfe_connector_upload_configuration_file(mocker):
    func = mocker.patch(
        "lib.terraform_connector.TerraformConnector.upload_configuration_file",
        return_value=create_mock_response(status_code=status.HTTP_202_ACCEPTED)
    )
    yield func
