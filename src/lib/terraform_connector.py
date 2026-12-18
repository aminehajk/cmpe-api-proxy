"""
Definition of TerraformConnector, a class to interact with
Terraform Enterprise Edition

Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/
"""

import requests
import os
import datetime

from loguru import logger
from typing import Any, BinaryIO, Dict, Optional

from lib.schemas import (
    ProjectCreate,
    ProjectUpdate,
    TerraformRequestBase,
    WorkspaceInput,
    WorkspaceVariableInputCreate,
    WorkspaceVariableInputPatch,
    WorkspaceAttributesInput
)
from schemas import WorkspaceVariableAttributesCreate
from lib.static import *


class TerraformConnector:

    def __init__(self, url: str, api_token: str):
        """
        :param url: url to the Terraform api instance
        :param api_token: token of the Terraform api instance
        """
        self.root_url = url
        self.token = api_token
    
    @property
    def headers(self) -> Dict:
        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/vnd.api+json"
        }
        
    def _build_headers(self, headers: Optional[Dict] = None) -> Optional[Dict]:
        return headers if headers else self.headers

    def _build_url(self, url: Optional[str] = None) -> str:
        complete_url = self.root_url
        if url:
            complete_url += url
        logger.debug(f"TFE url '{complete_url}'")        
        return complete_url
    
    def delete(
        self,
        url: Optional[str] = None,
        headers: Optional[Dict] = None
    ) -> requests.Response:
        headers = self._build_headers(headers)
        url = self._build_url(url)

        resp = requests.delete(url=url, headers=headers, verify=CA_BUNDLE_PATH)
        return resp

    def get(
        self,
        url: Optional[str] = None,
        params: Optional[Any] = None,
        headers: Optional[Dict] = None,
        stream: Optional[bool] = None,
        full_url: bool = False
    ) -> requests.Response:
        """
        :param url:
        :param params:
        :param headers:
        :param stream:
        :param full_url: boolean indicator in order to use the full url (True) or to build the url (False)
        """
        headers = self._build_headers(headers)
        if not full_url:
            url = self._build_url(url)

        resp = requests.get(url=url, params=params, headers=headers, stream=stream, verify=CA_BUNDLE_PATH)  # type: ignore[arg-type]
        return resp

    def patch(
        self,
        url: Optional[str] = None,
        headers: Optional[Dict] = None,
        data: Optional[Any] = None,
        json: Optional[Dict] = None
    ):
        headers = self._build_headers(headers)
        url = self._build_url(url)

        resp = requests.patch(url=url, data=data, json=json, headers=headers, verify=CA_BUNDLE_PATH)
        return resp
    
    def post(
        self,
        url: Optional[str] = None,
        headers: Optional[Dict] = None,
        data: Optional[Any] = None,
        json: Optional[Dict] = None,
        files: Optional[Dict[str, BinaryIO]] = None,
    ) -> requests.Response:
        headers = self._build_headers(headers)
        url = self._build_url(url)
        resp = requests.post(
            url=url,
            data=data,
            json=json,
            files=files,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )
        return resp

    def put(
        self,
        url: Optional[str] = None,
        headers: Optional[Dict] = None,
        data: Optional[Any] = None,
        json: Optional[Dict] = None,
        files: Optional[Dict[str, BinaryIO]] = None,
        ignore_root_url: bool = False
    ) -> requests.Response:
        """
        Send a PUT web request
        :param url: url to call or to reformatted with root url before call
        :param headers: headers of the query
        :param data: data of the query
        :param json: data to format to json of the query
        :param files: files to send in the query
        :param ignore_root_url: if True, the url is used as it is and not reformatted with root url
        """
        headers = self._build_headers(headers)
        if not ignore_root_url:
            url = self._build_url(url)

        resp = requests.put(
            url=url,  # type: ignore[arg-type]
            data=data,
            json=json,
            files=files,
            headers=headers,
            verify=CA_BUNDLE_PATH
        )
        return resp

    @classmethod
    def _build_pagination_params(
        cls,
        params: Optional[Dict[str, Any]] = None,
        page_number: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> Dict[str, Any]:
        """
        Build Terraform pagination parameters

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs#query-parameters
        :param page_number: number of the page to return
        :param page_size: size of items to return per page, maximum is 100
        :return: params updated with pagination parameters
        """
        params = params
        if not params:
            params = {}

        if page_number:
            params["page[number]"] = page_number
        if page_size:
            params["page[size]"] = page_size
        return params

    @classmethod
    def _build_search_query_params(
        cls,
        params: Optional[Dict[str, Any]] = None,
        q: Optional[str] = None,
        q_email: Optional[str] = None,
        q_name: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Build Terraform search query string parameters

        :param q: optional search query string
        :param q_email: optional search query string on email
        :param q_name: optional search query string on name
        :return: params updated with search query parameters
        """
        params = params
        if not params:
            params = {}

        if q:
            params["q"] = q
        if q_email:
            params["q[email]"] = q_email
        if q_name:
            params["q[name]"] = q_name
        return params

    def apply_run(self, run_id: str, comment: Optional[str] = None) -> requests.Response:
        """
        Applies a run

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/run#apply-a-run
        :param run_id: id of the run to apply
        :param comment: optional comment about the run
        :return requests.Response: Terraform response
        """
        logger.debug(f"run_id '{run_id}'")    
        url = TFE_URI_PATH_API_RUN_APPLY.format(run_id=run_id)
        if comment:
            payload = {"comment": comment}
        else:
            payload = {"comment": "Requested by cmpe_api_proxy"}
        return self.post(url=url, json=payload)

    def cancel_run(self, run_id: str, comment: Optional[str] = None) -> requests.Response:
        """
        Cancel a run

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/run#cancel-a-run
        :param run_id: id of the run to cancel
        :param comment: optional explanation for why the run was canceled
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_RUN_CANCEL.format(run_id=run_id)
        payload = {
            "comment": comment
        }

        return self.post(url=url, json=payload)

    def create_destroy_run(self, workspace_id: str) -> requests.Response:
        """
        Create a run : perform a plan and apply, using a configuration
        version and the workspace's current variable.
        This method destroys all provisioned resources.

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/run#create-a-run
        :param workspace_id:
        :return requests.Response: Terraform response
        """
        payload = {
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
        }

        return self.post(TFE_URI_PATH_API_RUNS, json=payload)

    def create_configuration_version(self, workspace_id: str) -> requests.Response:
        """
        Create a configuration version

        Documentation: https://developer.hashicorp.com/terraform/enterprise/api-docs/configuration-versions#create-a-configuration-version

        :param workspace_id: id of the workspace to create the new configuration version in
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_WORKSPACE_CONFIGURATION_VERSIONS.format(
            workspace_id=workspace_id
        )
        payload = {
            "data": {
                "type": "configuration-versions",
                "attributes": {
                    "auto-queue-runs": False
                }
            }
        }

        return self.post(url, json=payload)

    def create_project(
        self,
        organization_name: str,
        name: str,
        description: Optional[str] = ""
    ) -> requests.Response:
        """
        Create a project in an organization

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/projects#create-a-project
        :param organization_name: name of the create to create the project in
        :param name: name of the project
        :param description: description of the project
        :return requests.Response: Terraform response
        """
        logger.debug(f"name '{name}', description '{description}'")
        url = TFE_URI_PATH_API_ORGANIZATION_PROJECTS.format(organization_name=organization_name)

        payload = {
            "data": {
                "type": "projects",
                "attributes": {
                    "description": description,
                    "name": name
                }
            }
        }
        _ = TerraformRequestBase[ProjectCreate].model_validate(
            payload
        )  # Validation of the payload

        logger.info(f"Create a project on '{organization_name}', with payload : {payload}")
        return self.post(url, json=payload)

    def create_run(
        self,
        workspace_id: str,
        configuration_version_id: str
    ) -> requests.Response:
        """
        Create a run : perform a plan and apply, using a configuration
        version and the workspace current variable

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/run#create-a-run
        :param workspace_id: id of the workspace on which create a run
        :param configuration_version_id: id of the configuration version to run
        :return requests.Response: Terraform response
        """
        payload = {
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
            }
        }
        logger.debug(f"run creation requested '{workspace_id}'")
        return self.post(TFE_URI_PATH_API_RUNS, json=payload)

    def create_workspace(
        self,
        organization_name: str,
        tfe_project_id: str,
        workspace: WorkspaceAttributesInput
    ) -> requests.Response:
        """
        Create a workspace

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/workspaces#create-a-workspace
        :param organization_name: name of the organization in which create a project
        :param workspace_name: name of the workspace to create
        :param description: description of the workspace to create
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_ORGANIZATION_WORKSPACES.format(organization_name=organization_name)
        logger.info(f"workspace info: {workspace}")
        logger.info(f"workspace name: {workspace.name}")
        logger.info(f"workspace description: {workspace.description}")

        payload = {
            "data": {
                "type": "workspaces",
                "attributes": {
                    "name": workspace.name,
                    "description": workspace.description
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
        }
        _ = TerraformRequestBase[WorkspaceInput].model_validate(
            payload
        )  # Validation of the payload

        logger.info(f"Creating workspace with : {payload}")

        return self.post(url, json=payload)

    def create_workspace_variable(
        self,
        workspace_id: str,
        workspace_variable: WorkspaceVariableAttributesCreate
    ) -> requests.Response:
        """
        Create a variable in a workspace

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/workspace-variables#create-a-variable
        :param workspace_id: id of the workspace to create the variable in
        :param key: the name of the variable
        :param description: description of the variable
        :param category: whether this is a Terraform or environment variables, either "terraform" or "env"
        :param hcl: boolean, whether to evaluate the value of the variable as a string of HCL code
        :param sensitive: boolean, whether the value is sensitive
        :param value: value of the variable
        :return requests.Response: Terraform response
        """
        description = workspace_variable.description
        category = workspace_variable.category
        hcl = workspace_variable.hcl
        sensitive = workspace_variable.sensitive
        value = workspace_variable.value
        key = f"{workspace_variable.service}_{workspace_variable.name}"
        
        url = TFE_URI_PATH_API_WORKSPACE_VARIABLES.format(workspace_id=workspace_id)

        payload = {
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
        }
        _ = TerraformRequestBase[WorkspaceVariableInputCreate].model_validate(
            payload
        )  # Validation of the payload

        logger.info(f"Creating workspace variable with : {payload}")
        return self.post(url, json=payload)

    def delete_project(self, project_id: str) -> requests.Response:
        """
        Delete a project

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/projects#delete-a-project
        :param project_id: id of the project to delete
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_PROJECT.format(project_id=project_id)
        return self.delete(url)

    def delete_workspace_variable(self, workspace_id: str, variable_id: str) -> requests.Response:
        """
        Delete variable from a workspace
        :param workspace_id: id of the workspace that owns the variable
        :param variable_id: id of the variable to be deleted
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_WORKSPACE_VARIABLE.format(
            workspace_id=workspace_id,
            variable_id=variable_id
        )
        return self.delete(url)

    def get_account_details(self) -> requests.Response:
        """
        Get the account details

        Documentation : https://developer.hashicorp.com/terraform/cloud-docs/api-docs/account#get-your-account-details
        :return requests.Response: Terraform response
        """
        return self.get(TFE_URI_PATH_API_ACCOUNT_DETAILS)

    def get_configuration_version(self, configuration_id: str) -> requests.Response:
        """
        Get a Configuration Version

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/configuration-versions#show-a-configuration-version
        :param configuration_id: id of the organization
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_CONFIGURATION_VERSION.format(
            configuration_id=configuration_id
        )
        return self.get(url)

    def get_organization(self, organization_name: str) -> requests.Response:
        """
        Get an organization

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/organizations#show-an-organization
        :param organization_name: name of the organization
        :raises: HTTPError
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_ORGANIZATION.format(organization_name=organization_name)
        return self.get(url)

    def get_project(self, project_id: str) -> requests.Response:
        """
        Get a project

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/projects#show-project
        :param project_id: id of the project
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_PROJECT.format(project_id=project_id)
        logger.info(f"Retrieve project information : {url}")
        return self.get(url)

    def get_run_details(self, run_id: str) -> requests.Response:
        """
        Get details of a specific run

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/run#get-run-details
        :param run_id: id of the run
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_RUN.format(run_id=run_id)
        return self.get(url)

    def list_configuration_versions(
        self,
        workspace_id: str,
        page_number: Optional[int] = None,
        page_size: Optional[int] = None
    ) -> requests.Response:
        """
        List configuration versions

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/configuration-versions#list-configuration-versions
        :param workspace_id: id of the the workspace to list configurations from
        :param page_number: page to return, optional, default to first page if omitted
        :param page_size: number of organizations per page, optional, default to 20 if omitted
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_WORKSPACE_CONFIGURATION_VERSIONS.format(workspace_id=workspace_id)

        # Build params
        params = self._build_pagination_params(
            page_number=page_number,
            page_size=page_size
        )
        logger.info(f"List configuration version: url: {url}")
        logger.info(f"List configuration version: params: {params}")
        return self.get(url, params=params)

    def list_organizations(
        self,
        q: Optional[str] = None,
        q_email: Optional[str] = None,
        q_name: Optional[str] = None,
        page_number: Optional[int] = None,
        page_size: Optional[int] = None
    ) -> requests.Response:
        """
        List organizations

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/organizations#list-organizations
        :param q: optional search query string
        :param q_email: optional search query string on notification email
        :param q_name: optional search query string on organization name
        :param page_number: page to return, optional, default to first page if omitted
        :param page_size: number of organizations per page, optional, default to 20 if omitted
        :return requests.Response: Terraform response
        """
        # Build params
        params = self._build_search_query_params(
            q=q,
            q_email=q_email,
            q_name=q_name
        )
        params = self._build_pagination_params(
            params=params,
            page_number=page_number,
            page_size=page_size
        )
        logger.info(f"Retrieve organization information ")
        resp = self.get(TFE_URI_PATH_API_ORGANIZATIONS, params=params)
        return resp

    def list_projects(
        self,
        organization_name: str,
        q: Optional[str] = None,
        page_number: Optional[int] = None,
        page_size: Optional[int] = None
    ) -> requests.Response:
        """
        List projects from an organization

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/projects#list-projects
        :param organization_name: name of the organization to list the projects of
        :param q: optional search query string on project name, case sensitive
        :param page_number: page to return, optional, default to first page if omitted
        :param page_size: number of projects per page, optional, default to 20 if omitted
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_ORGANIZATION_PROJECTS.format(organization_name=organization_name)

        # Build params
        params = self._build_search_query_params(q=q)
        params = self._build_pagination_params(
            params=params,
            page_number=page_number,
            page_size=page_size
        )
        logger.info(f"Retrieve projects list ")
        return self.get(url, params=params)

    def list_runs(
        self,
        workspace_id: str,
        page_number: Optional[int] = None,
        page_size: Optional[int] = None
    ) -> requests.Response:
        """
        List runs in a workspace

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/run#list-runs-in-a-workspace
        :param workspace_id: id of the workspace to list runs for
        :param page_number: page to return, optional, default to first page if omitted
        :param page_size: number of runs per page, optional, default to 20 if omitted
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_WORKSPACE_RUNS.format(workspace_id=workspace_id)

        # Build params
        params = self._build_pagination_params(
            page_number=page_number,
            page_size=page_size
        )
        return self.get(url, params=params)

    def list_workspaces(
        self,
        organization_name: str,
        page_number: Optional[int] = None,
        page_size: Optional[int] = None
    ) -> requests.Response:
        """
        List workspaces from an organization

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/projects#list-projects
        :param organization_name: name of the organization to list the workspaces of
        :param page_number: page to return, optional, default to first page if omitted
        :param page_size: number of projects per page, optional, default to 20 if omitted
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_ORGANIZATION_WORKSPACES.format(
            organization_name=organization_name
        )

        # Build params
        params = self._build_pagination_params(
            page_number=page_number,
            page_size=page_size
        )
        logger.info(f"Retrieve workspaces list ")
        return self.get(url, params=params)
    
    def list_workspace_variables(
        self,
        workspace_id: str
    ) -> requests.Response:
        """
        List variables from a workspace

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/workspace-variables#list-variables
        :param workspace_id: id of the workspace
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_WORKSPACE_VARIABLES.format(workspace_id=workspace_id)
        return self.get(url)

    def list_registry_providers(
        self,
        organization_name: str,
        q: Optional[str] = None,
        page_number: Optional[int] = None,
        page_size: Optional[int] = None,
    ) -> requests.Response:
        """
        List the providers included in the private registry for an organization

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/private-registry/providers#list-terraform-registry-providers-for-an-organization
        :param organization_name: name of the organization
        :param q: optional search query string on project name, case sensitive
        :param page_number: page to return, optional, default to first page if omitted
        :param page_size: number of projects per page, optional, default to 20 if omitted
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_ORGANIZATION_REGISTRY_PROVIDERS.format(
            organization_name=organization_name
        )

        # Build params
        params = self._build_search_query_params(q=q)
        params = self._build_pagination_params(
            params=params,
            page_number=page_number,
            page_size=page_size
        )
        return self.get(url, params=params)
    
    def show_workspace(
        self,
        workspace_id: Optional[str] = None,
        organization_name: Optional[str] = None,
        workspace_name: Optional[str] = None
    ) -> requests.Response:
        """
        Fetch and describe a workspace by :
         - its id
         OR
         - by its name and its organization name

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/workspaces#show-workspace
        :param workspace_id: if of the workspace
        :param organization_name: name of the organization
        :param workspace_name: name of the workspace
        :return requests.Response: Terraform response
        """
        logger.info(f"Retrieve workspace information: w_id: {workspace_id}")
        logger.info(f"Retrieve workspace information: o_name: {organization_name}")
        logger.info(f"Retrieve workspace information: w_name: {workspace_name}")
        if workspace_id:
            url = TFE_URI_PATH_API_WORKSPACE.format(workspace_id=workspace_id)
        elif organization_name and workspace_name:
            url = TFE_URI_PATH_API_ORGANIZATION_WORKSPACE.format(
                organization_name=organization_name,
                workspace_name=workspace_name
            )

        logger.info(f"Retrieve workspace information about {url}")
        return self.get(url)

    def upload_configuration_file(
        self,
        upload_url: str,
        archive: bytes
    ) -> requests.Response:
        """
        Upload a  configuration files
        The url is provided in the `upload-url` attribute when creating a
        `configuration-versions` resource.
        After creation, the URL is hidden and no longer available.

        Documentation : https://developer.hashicorp.com/terraform/enterprise/api-docs/configuration-versions#upload-configuration-files
        :param upload_url: upload url of the configuration file
        :param archive: file-like, archive to upload
        """
        logger.debug(f"upload_url '{upload_url}'")
        #archive.seek(0)  # Reset the cursor to ensure to be at the beginning of the file
        #archive_data = archive.read()
        #logger.debug(f"archive.read '{archive_data}'")

        # Generate a unique filename based on the current date and time
        #timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        #temp_file_path = f"/tmp/dump-configfile_{timestamp}.txt"

        # Write the archive data to the temporary file
        #with open(temp_file_path, "wb") as temp_file:
        #    temp_file.write(archive_data)

        #logger.info(f"Configuration file written to {temp_file_path}")

        headers = {"Content-Type": "application/octet-stream"}
        return self.put(
            upload_url,
            data=archive,
            headers=headers,
            ignore_root_url=True
        )

    def update_project(
        self,
        project_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None
    ) -> requests.Response:
        """
        Update a project

        Documentation: https://developer.hashicorp.com/terraform/enterprise/api-docs/projects#update-a-project
        :param project_id: id of the project
        :param name: name of the project
        :param description: description of the project
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_PROJECT.format(project_id=project_id)

        attributes = {}
        if name:
            attributes["name"] = name

        if description:
            attributes["description"] = description

        payload = {
            "data": {
                "attributes": attributes,
                "type": "projects",
            }
        }
        _ = TerraformRequestBase[ProjectUpdate].model_validate(
            payload
        )  # Validation of the payload

        logger.info(f"Update project '{project_id}', with payload : {payload}")

        resp = self.patch(url, json=payload)
        logger.info("Response : ", resp.json())

        return resp

    def update_workspace(
        self,
        organization_name: Optional[str] = None,
        workspace_name: Optional[str] = None,
        workspace_id: Optional[str] = None,
        name: Optional[str] = None,
        description: Optional[str] = None
    ) -> requests.Response:
        """
        Update a workspace

        Documentation: https://developer.hashicorp.com/terraform/enterprise/api-docs/workspaces#update-a-workspace
        :param organization_name: name of the organization to which the workspace to edit belong
        :param workspace_name: name of the workspace to update
        :param workspace_id: id of the workspace that owns the variable
        :param name: new name of the workspace
        :param description: new description of the workspace
        :raises BadRequestConnectorException: if neither workspace_id or
        organization_name and workspace_name are defined
        :return requests.Response: Terraform response
        """
        if workspace_id:
            url = TFE_URI_PATH_API_WORKSPACE.format(workspace_id=workspace_id)
        elif organization_name and workspace_name:
            url = TFE_URI_PATH_API_ORGANIZATION_WORKSPACE.format(
                organization_name=organization_name,
                workspace_name=workspace_name
            )

        attributes = {}
        if name:
            attributes["name"] = name

        if description:
            attributes["description"] = description

        payload = {
            "data": {
                "attributes": attributes,
                "type": "workspaces",
            }
        }
        _ = TerraformRequestBase[WorkspaceInput].model_validate(
            payload
        )  # Validation of the payload
        return self.patch(url, json=payload)

    def update_workspace_variable(
        self,
        workspace_id: str,
        variable_id: str,
        value: Optional[str] = None,
        description: Optional[str] = None,
        hcl: Optional[bool] = None,
        sensitive: Optional[bool] = None
    ) -> requests.Response:
        """
        Update a variable from a workspace

        Documentation: https://developer.hashicorp.com/terraform/enterprise/api-docs/workspace-variables#update-variables
        :param workspace_id: id of the workspace that owns the variable
        :param variable_id: id of the variable to edit
        :param value: new value of the variable
        :param description: new description of the variable
        :param hcl: boolean, whether to evaluate the value of the variable as a string of HCL code
        :param sensitive: boolean, whether the value is sensitive
        :return requests.Response: Terraform response
        """
        url = TFE_URI_PATH_API_WORKSPACE_VARIABLE.format(
            workspace_id=workspace_id,
            variable_id=variable_id
        )
        
        if hcl and value:
            value = value.replace(":", "=").replace("'", '"')
        data_attributes = {}
        if value:
            data_attributes["value"] = value

        if description:
            data_attributes["description"] = description

        if hcl is not None:
            data_attributes["hcl"] = hcl  # type: ignore[assignment]

        if sensitive is not None:
            data_attributes["sensitive"] = sensitive  # type: ignore[assignment]

        payload = {
            "data": {
                "id": variable_id,
                "attributes": data_attributes,
                "type": "vars",
            }
        }
        _ = TerraformRequestBase[WorkspaceVariableInputPatch].model_validate(
            payload
        )  # Validation of the payload

        logger.info(f"Update variable '{variable_id}' from workspace '{workspace_id}', with payload : ", payload)
        return self.patch(url, json=payload)
    
    def get_healthcheck(self) -> requests.Response:
        """
        Get the diagnostics information

        Documentation : https://developer.hashicorp.com/terraform/enterprise/deploy/troubleshoot/perform-diagnostics
        :return requests.Response: Terraform response
        """
        return self.get(TFE_URI_PATH_HEALTHCHECK)