"""
Test module of TerraformConnector
"""

from unittest.mock import Mock

from io import BytesIO
from lib.terraform_connector import TerraformConnector

from schemas import WorkspaceVariableAttributesCreate

from lib.schemas import WorkspaceAttributesInput

from lib.static import *


class TestTerraformConnector:

    def test_init(self, faker):
        url = faker.url()
        api_token = faker.sha256()
        terraform_connector = TerraformConnector(
            url=url,
            api_token=api_token
        )
        assert terraform_connector.root_url == url
        assert terraform_connector.token == api_token

    def test_headers(self, terraform_connector):
        headers = terraform_connector.headers

        assert "Authorization" in headers
        assert "Content-Type" in headers
        assert headers["Authorization"] == f"Bearer {terraform_connector.token}"
        assert headers["Content-Type"] == "application/vnd.api+json"

    def test_build_headers(self, faker, terraform_connector):
        init_headers = faker.pydict(nb_elements=2)
        headers = terraform_connector._build_headers(init_headers)
        for key, value in init_headers.items():
            assert key in headers
            assert headers[key] == value

    def test_build_url_additional_url(self, faker, terraform_connector):
        url = faker.uri_path()
        complete_url = terraform_connector._build_url(url)
        assert complete_url == terraform_connector.root_url + url

    def test_build_url_no_additional_url(self, terraform_connector):
        url = terraform_connector._build_url()
        assert url == terraform_connector.root_url

    def test_delete(
        self,
        mock_requests_delete,
        terraform_connector
    ):
        terraform_connector.delete()

        mock_requests_delete.assert_called_once()
        mock_requests_delete.assert_called_with(
            url=terraform_connector.root_url,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_delete_additional_url(
        self,
        mock_requests_delete,
        faker,
        terraform_connector
    ):
        url = faker.uri_path()
        terraform_connector.delete(url=url)

        mock_requests_delete.assert_called_once()
        mock_requests_delete.assert_called_with(
            url=terraform_connector.root_url + url,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_delete_headers(
        self,
        mock_requests_delete,
        faker,
        terraform_connector
    ):
        headers = faker.pydict(nb_elements=2)
        terraform_connector.delete(headers=headers)

        mock_requests_delete.assert_called_once()
        mock_requests_delete.assert_called_with(
            url=terraform_connector.root_url,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )

    def test_get(
        self,
        mock_requests_get,
        terraform_connector
    ):
        terraform_connector.get()

        mock_requests_get.assert_called_once()
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url,
            params=None,
            headers=terraform_connector.headers,
            stream=None,
            verify=CA_BUNDLE_PATH
        )

    def test_get_additional_url(
        self,
        mock_requests_get,
        faker,
        terraform_connector
    ):
        url = faker.uri_path()
        terraform_connector.get(url=url)

        mock_requests_get.assert_called_once()
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + url,
            params=None,
            headers=terraform_connector.headers,
            stream=None,
            verify=CA_BUNDLE_PATH
        )

    def test_get_headers(
        self,
        mock_requests_get,
        faker,
        terraform_connector
    ):
        headers = faker.pydict(nb_elements=2)
        terraform_connector.get(headers=headers)

        mock_requests_get.assert_called_once()
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url,
            params=None,
            headers=headers,
            stream=None,
            verify=CA_BUNDLE_PATH
        )

    def test_get_params(
        self,
        mock_requests_get,
        faker,
        terraform_connector
    ):
        params = faker.pydict(nb_elements=2)
        terraform_connector.get(params=params)

        mock_requests_get.assert_called_once()
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url,
            params=params,
            headers=terraform_connector.headers,
            stream=None,
            verify=CA_BUNDLE_PATH
        )

    def test_get_stream(
        self,
        mock_requests_get,
        faker,
        terraform_connector
    ):
        stream = faker.boolean()
        terraform_connector.get(stream=stream)

        mock_requests_get.assert_called_once()
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url,
            params=None,
            headers=terraform_connector.headers,
            stream=stream,
            verify=CA_BUNDLE_PATH
        )

    def test_patch(
        self,
        mock_requests_patch,
        terraform_connector
    ):
        terraform_connector.patch()

        mock_requests_patch.assert_called_once()
        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_patch_additional_url(
        self,
        mock_requests_patch,
        faker,
        terraform_connector
    ):
        url = faker.uri_path()
        terraform_connector.patch(url=url)

        mock_requests_patch.assert_called_once()
        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url + url,
            data=None,
            json=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_patch_data(
        self,
        mock_requests_patch,
        faker,
        terraform_connector
    ):
        data = faker.pylist()
        terraform_connector.patch(data=data)

        mock_requests_patch.assert_called_once()
        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url,
            data=data,
            json=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_patch_headers(
        self,
        mock_requests_patch,
        faker,
        terraform_connector
    ):
        headers = faker.pydict(nb_elements=2)
        terraform_connector.patch(headers=headers)

        mock_requests_patch.assert_called_once()
        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )

    def test_patch_json(
        self,
        mock_requests_patch,
        faker,
        terraform_connector
    ):
        json = faker.pydict()
        terraform_connector.patch(json=json)

        mock_requests_patch.assert_called_once()
        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=json,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_post(
        self,
        mock_requests_post,
        terraform_connector
    ):
        terraform_connector.post()

        mock_requests_post.assert_called_once()
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_post_additional_url(
        self,
        mock_requests_post,
        faker,
        terraform_connector
    ):
        url = faker.uri_path()
        terraform_connector.post(url=url)

        mock_requests_post.assert_called_once()
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + url,
            data=None,
            json=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_post_data(
        self,
        mock_requests_post,
        faker,
        terraform_connector
    ):
        data = faker.pylist()
        terraform_connector.post(data=data)

        mock_requests_post.assert_called_once()
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url,
            data=data,
            json=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_post_files(
        self,
        mock_requests_post,
        faker,
        terraform_connector
    ):
        files = {faker.file_name(): faker.binary(length=8)}
        terraform_connector.post(files=files)

        mock_requests_post.assert_called_once()
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            files=files,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_post_headers(
        self,
        mock_requests_post,
        faker,
        terraform_connector
    ):
        headers = faker.pydict(nb_elements=2)
        terraform_connector.post(headers=headers)

        mock_requests_post.assert_called_once()
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            files=None,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )

    def test_post_json(
        self,
        mock_requests_post,
        faker,
        terraform_connector
    ):
        json = faker.pydict()
        terraform_connector.post(json=json)

        mock_requests_post.assert_called_once()
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            files=None,
            json=json,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_put(
        self,
        mock_requests_put,
        terraform_connector
    ):
        terraform_connector.put()

        mock_requests_put.assert_called_once()
        mock_requests_put.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_put_additional_url(
        self,
        mock_requests_put,
        faker,
        terraform_connector
    ):
        url = faker.uri_path()
        terraform_connector.put(url=url)

        mock_requests_put.assert_called_once()
        mock_requests_put.assert_called_with(
            url=terraform_connector.root_url + url,
            data=None,
            json=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_put_data(
        self,
        mock_requests_put,
        faker,
        terraform_connector
    ):
        data = faker.pylist()
        terraform_connector.put(data=data)

        mock_requests_put.assert_called_once()
        mock_requests_put.assert_called_with(
            url=terraform_connector.root_url,
            data=data,
            json=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_put_files(
        self,
        mock_requests_put,
        faker,
        terraform_connector
    ):
        files = {faker.file_name(): faker.binary(length=8)}
        terraform_connector.put(files=files)

        mock_requests_put.assert_called_once()
        mock_requests_put.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            files=files,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_put_headers(
        self,
        mock_requests_put,
        faker,
        terraform_connector
    ):
        headers = faker.pydict(nb_elements=2)
        terraform_connector.put(headers=headers)

        mock_requests_put.assert_called_once()
        mock_requests_put.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=None,
            files=None,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )

    def test_put_json(
        self,
        mock_requests_put,
        faker,
        terraform_connector
    ):
        json = faker.pydict()
        terraform_connector.put(json=json)

        mock_requests_put.assert_called_once()
        mock_requests_put.assert_called_with(
            url=terraform_connector.root_url,
            data=None,
            json=json,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_apply_run(self, mock_requests_post, faker, terraform_connector):
        run_id = faker.word()
        comment = faker.sentence()
        terraform_connector.apply_run(
            run_id=run_id,
            comment=comment
        )
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_RUN_APPLY.format(run_id=run_id),
            data=None,
            json={"comment": comment},
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_build_pagination_params_page_number(self, faker):
        page_number = faker.random_int()
        initial_params = faker.pydict(nb_elements=faker.random_int(0, 5))
        initial_size = len(initial_params)

        params = TerraformConnector._build_pagination_params(
            params=initial_params,
            page_number=page_number
        )
        assert len(params) == 1 + initial_size
        assert not params.get("page[size]")
        assert params.get("page[number]") == page_number

    def test_build_pagination_params_page_size(self, faker):
        page_size = faker.random_int()
        initial_params = faker.pydict(nb_elements=faker.random_int(0, 5))
        initial_size = len(initial_params)

        params = TerraformConnector._build_pagination_params(
            params=initial_params,
            page_size=page_size
        )
        assert len(params) == 1 + initial_size
        assert params.get("page[size]") == page_size
        assert not params.get("page[number]")

    def test_build_pagination_params(self, faker):
        page_number = faker.random_int()
        page_size = faker.random_int()
        initial_params = faker.pydict(nb_elements=faker.random_int(0, 5))
        initial_size = len(initial_params)

        params = TerraformConnector._build_pagination_params(
            params=initial_params,
            page_size=page_size,
            page_number=page_number
        )
        assert len(params) == 2 + initial_size
        assert params.get("page[size]") == page_size
        assert params.get("page[number]") == page_number

    def test_build_search_query_params_q(self, faker):
        q = faker.word()
        initial_params = faker.pydict(nb_elements=faker.random_int(0, 5))
        initial_size = len(initial_params)

        params = TerraformConnector._build_search_query_params(
            params=initial_params,
            q=q
        )
        assert len(params) == 1 + initial_size
        assert params.get("q") == q
        assert not params.get("q[email]")
        assert not params.get("q[name]")

    def test_build_search_query_params_q_email(self, faker):
        q_email = faker.email()
        initial_params = faker.pydict(nb_elements=faker.random_int(0, 5))
        initial_size = len(initial_params)

        params = TerraformConnector._build_search_query_params(
            params=initial_params,
            q_email=q_email
        )
        assert len(params) == 1 + initial_size
        assert not params.get("q")
        assert params.get("q[email]") == q_email
        assert not params.get("q[name]")

    def test_build_search_query_params_q_name(self, faker):
        q_name = faker.name()
        initial_params = faker.pydict(nb_elements=faker.random_int(0, 5))
        initial_size = len(initial_params)

        params = TerraformConnector._build_search_query_params(
            params=initial_params,
            q_name=q_name
        )
        assert len(params) == 1 + initial_size
        assert not params.get("q")
        assert not params.get("q[email]")
        assert params.get("q[name]") == q_name

    def test_build_search_query_params(self, faker):
        q = faker.word()
        q_email = faker.email()
        q_name = faker.name()
        initial_params = faker.pydict(nb_elements=faker.random_int(0, 5))
        initial_size = len(initial_params)

        params = TerraformConnector._build_search_query_params(
            params=initial_params,
            q=q,
            q_email=q_email,
            q_name=q_name
        )
        assert len(params) == 3 + initial_size
        assert params.get("q") == q
        assert params.get("q[email]") == q_email
        assert params.get("q[name]") == q_name

    def test_cancel_run(
        self,
        mock_requests_post,
        faker,
        terraform_connector
    ):
        run_id = faker.word()
        comment = faker.sentence()
        terraform_connector.cancel_run(
            run_id=run_id,
            comment=comment
        )
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_RUN_CANCEL.format(run_id=run_id),
            data=None,
            json={"comment": comment},
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_create_destroy_run(
        self,
        tfe_run_details_json,
        faker,
        mock_requests_post,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_run_details_json
        mock_requests_post.return_value = mock_response

        workspace_id = faker.word()

        run = terraform_connector.create_destroy_run(workspace_id)

        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_RUNS,
            json={
                "data": {
                    "attributes": {
                        "message": "Triggered via API",
                        "is-destroy": True
                    },
                    "type": "runs",
                    "relationships": {
                        "workspace": {
                            "data": {
                                "type": "workspaces",
                                "id": workspace_id
                            }
                        }
                    },
                }
            },
            data=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert run.json() == mock_requests_post().json()
        assert run.json().get("data") == tfe_run_details_json.get("data")

    def test_create_configuration_version(
        self,
        faker,
        mock_requests_post,
        tfe_configuration_version_created_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_configuration_version_created_json
        mock_requests_post.return_value = mock_response

        workspace_id = faker.word()

        configuration_version = terraform_connector.create_configuration_version(workspace_id)
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_CONFIGURATION_VERSIONS.format(
                workspace_id=workspace_id
            ),
            data=None,
            json={
                "data": {
                    "type": "configuration-versions",
                    "attributes": {
                        "auto-queue-runs": False
                    }
                }
            },
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert configuration_version.json() == mock_requests_post().json()
        assert configuration_version.json().get("data") == tfe_configuration_version_created_json.get("data")

    def test_create_project(
        self,
        mock_requests_post,
        faker,
        tfe_project_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_project_json
        mock_requests_post.return_value = mock_response

        organization_name = faker.word()
        name = faker.word()
        while len(name) < 3:
            name = faker.word()
        description = faker.sentence()

        project = terraform_connector.create_project(
            organization_name=organization_name,
            name=name,
            description=description
        )
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION_PROJECTS.format(
                organization_name=organization_name
            ),
            json={
                "data": {
                    "type": "projects",
                    "attributes": {
                        "description": description,
                        "name": name
                    }
                }
            },
            data=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert project.json() == mock_requests_post().json()
        assert project.json().get("data") == tfe_project_json.get("data")

    def test_create_run(
        self,
        mock_requests_post,
        faker,
        tfe_run_details_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_run_details_json
        mock_requests_post.return_value = mock_response

        workspace_id = faker.word()
        configuration_version_id = faker.word()

        run = terraform_connector.create_run(workspace_id, configuration_version_id)
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_RUNS,
            json={
                "data": {
                    "attributes": {
                        "message": "Triggered via API"
                    },
                    "type": "runs",
                    "relationships": {
                        "workspace": {
                            "data": {
                                "type": "workspaces",
                                "id": workspace_id
                            }
                        },
                        "configuration-version": {
                            "data": {
                                "type": "configuration-versions",
                                "id": configuration_version_id
                            }
                        },
                    },
                },
            },
            data=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert run.json() == mock_requests_post().json()
        assert run.json().get("data") == tfe_run_details_json.get("data")

    def test_create_workspace(
        self,
        mock_requests_post,
        faker,
        tfe_workspace_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_workspace_json
        mock_requests_post.return_value = mock_response

        organization_name = faker.word()
        workspace_name = faker.word()
        description = faker.sentence()
        tfe_project_id = faker.word()
        workspace = WorkspaceAttributesInput(
            name = workspace_name,
            description = description
        )
        
        payload = {
            "data": {
                "type": "workspaces",
                "attributes": {
                    "name": workspace_name,
                    "description": description
                },
                "relationships": {
                    "project": {
                        "data": {
                            "type": "projects",
                            "id": tfe_project_id
                        }
                    }
                }
            }
        } # t-3P30 id project on terraform TODO project must be created and retrieved automaticaly

        workspace = terraform_connector.create_workspace(
            organization_name=organization_name,
            tfe_project_id=tfe_project_id,
            workspace=workspace
        )
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION_WORKSPACES.format(
                organization_name=organization_name
            ),
            data=None,
            json=payload,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert workspace.json() == mock_requests_post().json()
        assert workspace.json().get("data") == tfe_workspace_json.get("data")
        
    def test_create_workspace_variable(
        self,
        mock_requests_post,
        faker,
        tfe_workspace_variable_json,
        terraform_connector,
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_workspace_variable_json
        mock_requests_post.return_value = mock_response

        workspace_id = faker.word()
        
        description = faker.sentence()
        category = faker.random_element(["terraform", "env"])
        hcl = faker.boolean()
        sensitive = faker.boolean()
        value = faker.word()
        service = faker.word()
        name = faker.word()
        key = f"{service}_{name}"
        
        payload = WorkspaceVariableAttributesCreate(
            service = service,
            name = name,
            description=description,
            category=category,
            hcl=hcl,
            sensitive=sensitive,
            value=value
        )

        workspace_variable = terraform_connector.create_workspace_variable(
            workspace_id=workspace_id,
            workspace_variable=payload
        )

        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_VARIABLES.format(
                workspace_id=workspace_id
            ),
            json={
                "data": {
                    "type": "vars",
                    "attributes": {
                        "key": key,
                        "value": value,
                        "description": description,
                        "category": category,
                        "hcl": hcl,
                        "sensitive": sensitive
                    }
                }
            },
            data=None,
            files=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert workspace_variable.json() == mock_requests_post().json()
        assert workspace_variable.json().get("data") == tfe_workspace_variable_json.get("data")

    def test_delete_project(
        self,
        mock_requests_delete,
        faker,
        terraform_connector
    ):
        project_id = faker.word()

        terraform_connector.delete_project(project_id=project_id)
        mock_requests_delete.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_PROJECT.format(
                project_id=project_id
            ),
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_delete_workspace_variable(
        self,
        mock_requests_delete,
        faker,
        terraform_connector
    ):
        workspace_id = faker.word()
        variable_id = faker.word()

        terraform_connector.delete_workspace_variable(
            workspace_id=workspace_id,
            variable_id=variable_id
        )
        mock_requests_delete.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_VARIABLE.format(
                workspace_id=workspace_id, variable_id=variable_id
            ),
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )

    def test_get(self, mock_requests_get, faker, terraform_connector):
        url = faker.uri_path()
        params = faker.pydict(nb_elements=2)
        headers = faker.pydict(nb_elements=2)

        _ = terraform_connector.get(
            url=url,
            params=params,
            headers=headers
        )
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + url,
            params=params,
            headers=headers,
            stream=None,
            verify=CA_BUNDLE_PATH
        )

    def test_get_account_details(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_account_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_account_json
        mock_requests_get.return_value = mock_response

        account = terraform_connector.get_account_details()
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ACCOUNT_DETAILS,
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert account.json() == mock_requests_get().json()
        assert account.json().get("data") == tfe_account_json.get("data")

    def test_get_configuration_version(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_configuration_version_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_configuration_version_json
        mock_requests_get.return_value = mock_response

        configuration_id = faker.word()

        configuration_version = terraform_connector.get_configuration_version(configuration_id)
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_CONFIGURATION_VERSION.format(
                configuration_id=configuration_id
            ),
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert configuration_version.json() == mock_requests_get().json()
        assert configuration_version.json().get("data") == tfe_configuration_version_json.get("data")

    def test_get_organization(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_organization_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_organization_json
        mock_requests_get.return_value = mock_response

        organization_name = faker.word()

        organization = terraform_connector.get_organization(organization_name)
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION.format(
                organization_name=organization_name
            ),
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert organization.json() == mock_requests_get().json()
        assert organization.json().get("data") == tfe_organization_json.get("data")

    def test_get_project(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_project_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_project_json
        mock_requests_get.return_value = mock_response

        project_id = faker.word()

        project = terraform_connector.get_project(project_id)

        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_PROJECT.format(
                project_id=project_id
            ),
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert project.json() == mock_requests_get().json()
        assert project.json().get("data") == tfe_project_json.get("data")

    def test_get_run_details(self, mock_requests_get, faker, tfe_run_details_json, terraform_connector):
        mock_response = Mock()
        mock_response.json.return_value = tfe_run_details_json
        mock_requests_get.return_value = mock_response

        run_id = faker.word()

        run = terraform_connector.get_run_details(run_id=run_id)

        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_RUN.format(run_id=run_id),
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert run.json() == mock_requests_get().json()
        assert run.json().get("data") == tfe_run_details_json.get("data")

    def test_list_configuration_versions(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_configuration_versions_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_configuration_versions_json
        mock_requests_get.return_value = mock_response

        workspace_id = faker.word()

        response_configuration_versions = terraform_connector.list_configuration_versions(
            workspace_id=workspace_id
        )
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_CONFIGURATION_VERSIONS.format(
                workspace_id=workspace_id
            ),
            params={},
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert response_configuration_versions.json() == tfe_configuration_versions_json
        assert len(response_configuration_versions.json().get("data")) > 0

    def test_list_organizations(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_organizations_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_organizations_json

        mock_requests_get.return_value = mock_response

        response_organizations = terraform_connector.list_organizations()
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATIONS,
            params={},
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert response_organizations.json() == tfe_organizations_json
        assert len(response_organizations.json().get("data")) > 0

    def test_list_projects(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_projects_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_projects_json
        mock_requests_get.return_value = mock_response

        organization_name = faker.word()

        response_projects = terraform_connector.list_projects(organization_name)
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION_PROJECTS.format(
                organization_name=organization_name
            ),
            params={},
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert response_projects.json() == tfe_projects_json
        assert len(response_projects.json().get("data")) > 0

    def test_list_registry_providers(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_providers_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_providers_json
        mock_requests_get.return_value = mock_response

        organization_name = faker.word()

        response_providers = terraform_connector.list_registry_providers(organization_name=organization_name)
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION_REGISTRY_PROVIDERS.format(
                organization_name=organization_name
            ),
            params={},
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert response_providers.json() ==tfe_providers_json
        assert len(response_providers.json().get("data")) > 0

    def test_list_runs(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_runs_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_runs_json
        mock_requests_get.return_value = mock_response

        workspace_id = faker.word()

        response_projects = terraform_connector.list_runs(workspace_id=workspace_id)
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_RUNS.format(
                workspace_id=workspace_id
            ),
            params={},
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH

        )
        assert response_projects.json() == tfe_runs_json
        assert len(response_projects.json().get("data")) > 0

    def test_list_workspaces(
        self,
        mock_requests_get,
        faker,
        terraform_connector,
        tfe_workspaces_json
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_workspaces_json
        mock_requests_get.return_value = mock_response

        organization_name = faker.word()

        response_projects = terraform_connector.list_workspaces(organization_name)
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION_WORKSPACES.format(
                organization_name=organization_name
            ),
            params={},
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert response_projects.json() == tfe_workspaces_json
        assert len(response_projects.json().get("data")) > 0

    def test_list_workspace_variables_from_workspace_id(
        self,
        mock_requests_get,
        faker,
        tfe_workspace_variables_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = tfe_workspace_variables_json
        mock_requests_get.return_value = mock_response

        workspace_id = faker.word()

        response_workspace_variables = terraform_connector.list_workspace_variables(
            workspace_id=workspace_id
        )

        assert response_workspace_variables.json() == tfe_workspace_variables_json
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_VARIABLES.format(
                workspace_id=workspace_id
            ),
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert len(response_workspace_variables.json().get("data")) > 0

    # def test_list_workspace_variables_from_workspace_name(
    #     self,
    #     mock_requests_get,
    #     mock_tfe_connector_show_workspace,
    #     faker,
    #     tfe_workspace_variables_json,
    #     terraform_connector
    # ):
    #     mock_response = Mock()
    #     mock_response.json.return_value = tfe_workspace_variables_json
    #     mock_requests_get.return_value = mock_response

    #     organization_name = faker.word()
    #     workspace_name = faker.word()
    #     workspace = mock_tfe_connector_show_workspace.return_value

    #     response_workspace_variables = terraform_connector.list_workspace_variables(
    #         organization_name=organization_name,
    #         workspace_name=workspace_name
    #     )

    #     assert response_workspace_variables.json() == tfe_workspace_variables_json
    #     mock_requests_get.assert_called_with(
    #         url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_VARIABLES.format(
    #             workspace_id=workspace.id
    #         ),
    #         params=None,
    #         stream=None,
    #         headers=terraform_connector.headers,
    #         verify=CA_BUNDLE_PATH
    #     )
    #     assert len(response_workspace_variables.json().get("data")) > 0

    def test_post(self, mock_requests_post, faker, terraform_connector):
        url = faker.uri_path()
        headers = faker.pydict(nb_elements=2)
        data = faker.pydict(nb_elements=2)

        _ = terraform_connector.post(
            url=url,
            data=data,
            headers=headers
        )
        mock_requests_post.assert_called_with(
            url=terraform_connector.root_url + url,
            data=data,
            json=None,
            files=None,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )

    def test_put(self, mock_requests_put, faker, terraform_connector):
        url = faker.uri_path()
        headers = faker.pydict(nb_elements=2)
        data = faker.pydict(nb_elements=2)

        _ = terraform_connector.put(
            url=url,
            data=data,
            headers=headers
        )
        mock_requests_put.assert_called_with(
            url=terraform_connector.root_url + url,
            data=data,
            json=None,
            files=None,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )

    def test_show_workspace_from_workspace_id(
        self,
        mock_requests_get,
        faker,
        tfe_workspace_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.json.return_value = tfe_workspace_json
        mock_requests_get.return_value = mock_response

        workspace_id = faker.word()

        workspace = terraform_connector.show_workspace(workspace_id=workspace_id)
        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE.format(
                workspace_id=workspace_id
            ),
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert workspace.json() == mock_requests_get().json()
        assert workspace.json().get("data") == tfe_workspace_json.get("data")

    def test_show_workspace_from_workspace_name(
        self,
        mock_requests_get,
        faker,
        tfe_workspace_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = tfe_workspace_json
        mock_requests_get.return_value = mock_response

        organization_name = faker.word()
        workspace_name = faker.word()

        workspace = terraform_connector.show_workspace(
            organization_name=organization_name,
            workspace_name=workspace_name
        )

        mock_requests_get.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION_WORKSPACE.format(
                organization_name=organization_name,
                workspace_name=workspace_name
            ),
            params=None,
            stream=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert workspace.json() == mock_requests_get().json()
        assert workspace.json().get("data") == tfe_workspace_json.get("data")

    def test_update_project(
        self,
        faker,
        mock_requests_patch,
        tfe_project_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = tfe_project_json

        mock_requests_patch.return_value = mock_response

        project_id = faker.word()
        name = faker.word()
        while len(name) < 3:
            name = faker.word()
        description = faker.sentence()

        project = terraform_connector.update_project(
            project_id=project_id,
            name=name,
            description=description
        )

        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_PROJECT.format(project_id=project_id),
            json={
                "data": {
                    "attributes": {
                        "name": name,
                        "description": description
                    },
                    "type": "projects",
                }
            },
            data=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert project.json() == mock_requests_patch().json()
        assert project.json().get("data") == tfe_project_json.get("data")

    def test_update_workspace_from_workspace_id(
        self,
        faker,
        mock_requests_patch,
        tfe_workspace_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = tfe_workspace_json
        mock_requests_patch.return_value = mock_response

        organization_name = faker.word()
        workspace_name = faker.word()
        workspace_id = faker.word()
        description = faker.sentence()
        name = faker.word()

        workspace_variable = terraform_connector.update_workspace(
            workspace_id=workspace_id,
            description=description,
            name=name
        )

        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE.format(
                workspace_id=workspace_id
            ),
            json={
                "data": {
                    "attributes": {
                        "name": name,
                        "description": description
                    },
                    "type": "workspaces",
                }
            },
            data=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert workspace_variable.json() == mock_requests_patch().json()
        assert workspace_variable.json().get("data") == tfe_workspace_json.get("data")

    def test_update_workspace_from_workspace_name(
        self,
        faker,
        mock_requests_patch,
        tfe_workspace_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = tfe_workspace_json
        mock_requests_patch.return_value = mock_response

        organization_name = faker.word()
        workspace_name = faker.word()
        description = faker.sentence()
        name = faker.word()

        workspace_variable = terraform_connector.update_workspace(
            organization_name=organization_name,
            workspace_name=workspace_name,
            description=description,
            name=name
        )

        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_ORGANIZATION_WORKSPACE.format(
                organization_name=organization_name,
                workspace_name=workspace_name
            ),
            json={
                "data": {
                    "attributes": {
                        "name": name,
                        "description": description
                    },
                    "type": "workspaces",
                }
            },
            data=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert workspace_variable.json() == mock_requests_patch().json()
        assert workspace_variable.json().get("data") == tfe_workspace_json.get("data")

    def test_update_workspace_variable(
        self,
        faker,
        mock_requests_patch,
        tfe_workspace_variable_json,
        terraform_connector
    ):
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = tfe_workspace_variable_json
        mock_requests_patch.return_value = mock_response

        workspace_id = faker.word()
        variable_id = faker.word()
        description = faker.sentence()
        hcl = faker.boolean()
        sensitive = faker.boolean()
        value = faker.word()

        workspace_variable = terraform_connector.update_workspace_variable(
            workspace_id=workspace_id,
            variable_id=variable_id,
            description=description,
            hcl=hcl,
            sensitive=sensitive,
            value=value
        )

        mock_requests_patch.assert_called_with(
            url=terraform_connector.root_url + TFE_URI_PATH_API_WORKSPACE_VARIABLE.format(
                workspace_id=workspace_id,
                variable_id=variable_id
            ),
            json={
                "data": {
                    "id": variable_id,
                    "attributes": {
                        "description": description,
                        "hcl": hcl,
                        "sensitive": sensitive,
                        "value": value
                    },
                    "type": "vars",
                }
            },
            data=None,
            headers=terraform_connector.headers,
            verify=CA_BUNDLE_PATH
        )
        assert workspace_variable.json() == mock_requests_patch().json()
        assert workspace_variable.json().get("data") == tfe_workspace_variable_json.get("data")

    def test_upload_configuration_file(self, faker, mock_requests_put, terraform_connector):
        upload_url = faker.uri()
        archive = BytesIO(faker.binary(length=10))
        headers = {'Content-Type': 'application/octet-stream'}

        # Lire les données du fichier avant de les passer à la méthode put
        archive_data = archive.read()
        archive.seek(0)  # Remettre le curseur au début du fichier

        terraform_connector.upload_configuration_file(
            upload_url=upload_url,
            archive=archive
        )

        mock_requests_put.assert_called_with(
            url=upload_url,
            data=archive,
            json=None,
            files=None,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )