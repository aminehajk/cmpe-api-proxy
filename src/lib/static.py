"""
Module of definition of constants used for Terraform
"""

TFE_ORGANIZATION = "ei-cloud"

TFE_URI_PATH_HEALTHCHECK = "_health_check"

TFE_URI_PATH_APIROOT = "api/v2/"

TFE_URI_PATH_API_ACCOUNT_DETAILS                         = TFE_URI_PATH_APIROOT + "account/details"
        
TFE_URI_PATH_API_CONFIGURATION_VERSION                   = TFE_URI_PATH_APIROOT + "configuration-versions/{configuration_id}/"
        
TFE_URI_PATH_API_ORGANIZATIONS                           = TFE_URI_PATH_APIROOT + "organizations/"
TFE_URI_PATH_API_ORGANIZATION                            = TFE_URI_PATH_APIROOT + "organizations/{organization_name}/"
TFE_URI_PATH_API_ORGANIZATION_PROJECTS                   = TFE_URI_PATH_APIROOT + "organizations/{organization_name}/projects/"
TFE_URI_PATH_API_ORGANIZATION_WORKSPACES                 = TFE_URI_PATH_APIROOT + "organizations/{organization_name}/workspaces/"
TFE_URI_PATH_API_ORGANIZATION_WORKSPACE                  = TFE_URI_PATH_APIROOT + "organizations/{organization_name}/workspaces/{workspace_name}/"
TFE_URI_PATH_API_ORGANIZATION_REGISTRY_PROVIDERS         = TFE_URI_PATH_APIROOT + "organizations/{organization_name}/registry-providers/"
TFE_URI_PATH_API_ORGANIZATION_REGISTRY_PROVIDER_VERSIONS = TFE_URI_PATH_APIROOT + "organizations/{organization_name}/registry-providers/{registry_type}/{organization_name}/{registry_provider_name}/versions/"

TFE_URI_PATH_API_PROJECT                                 = TFE_URI_PATH_APIROOT + "projects/{project_id}/"

TFE_URI_PATH_API_RUNS                                    = TFE_URI_PATH_APIROOT + "runs/"
TFE_URI_PATH_API_RUN                                     = TFE_URI_PATH_APIROOT + "runs/{run_id}/"
TFE_URI_PATH_API_RUN_APPLY                               = TFE_URI_PATH_APIROOT + "runs/{run_id}/actions/apply"
TFE_URI_PATH_API_RUN_CANCEL                              = TFE_URI_PATH_APIROOT + "runs/{run_id}/actions/cancel"

TFE_URI_PATH_API_WORKSPACES                              = TFE_URI_PATH_APIROOT + "workspaces/"
TFE_URI_PATH_API_WORKSPACE                               = TFE_URI_PATH_APIROOT + "workspaces/{workspace_id}/"
TFE_URI_PATH_API_WORKSPACE_CONFIGURATION_VERSIONS        = TFE_URI_PATH_APIROOT + "workspaces/{workspace_id}/configuration-versions/"
TFE_URI_PATH_API_WORKSPACE_RUNS                          = TFE_URI_PATH_APIROOT + "workspaces/{workspace_id}/runs/"
TFE_URI_PATH_API_WORKSPACE_VARIABLES                     = TFE_URI_PATH_APIROOT + "workspaces/{workspace_id}/vars/"
TFE_URI_PATH_API_WORKSPACE_VARIABLE                      = TFE_URI_PATH_APIROOT + "workspaces/{workspace_id}/vars/{variable_id}/"

WORKSPACE_NOT_FOUND = "TFE workspace not found"

PROJECT_NOT_FOUND = "TFE project not found : " + "{tfe_project_name}"

CA_BUNDLE_PATH = "/etc/pki/tls/certs/cmcic_ca_bundle.crt"