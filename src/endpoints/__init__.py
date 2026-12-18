"""
Module for terraform/ endpoints
"""

from fastapi import APIRouter

from endpoints import (
    configuration_file,
    configuration_versions,
    organizations,
    projects,
    runs,
    workspaces,
    account,
    status,
)

router = APIRouter()
router.include_router(status.router)

terraform_router = APIRouter(prefix="/terraform")
terraform_router.include_router(configuration_file.router,tags=["configuration file"])
terraform_router.include_router(configuration_versions.router,tags=["configuration versions"])
terraform_router.include_router(organizations.router,tags=["organizations"])
terraform_router.include_router(projects.router,tags=["projects"])
terraform_router.include_router(runs.router,tags=["runs"])
terraform_router.include_router(workspaces.router,tags=["workspaces"])
terraform_router.include_router(account.router,tags=["account"])
router.include_router(terraform_router)

__all__ = [
    "router"
]