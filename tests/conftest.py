import os

from faker import Faker
from fastapi.testclient import TestClient
from pytest import fixture

os.environ["TERRAFORM_TOKEN"] ="ABCD.atlasv1.EFG"
os.environ["TERRAFORM_URL"] = "https://terraform.dev.fr/api/v2/"

from app import app
from config.getter import get_terraform_settings


pytest_plugins = (
    "tests.fixtures.config",
    "tests.fixtures.files",
    "tests.fixtures.lib",
    "tests.fixtures.mock"
)

@fixture
def terraform_url() -> str:
    return "https://terraform.dev.fr/api/v2/"


@fixture
def terraform_token() -> str:
    return "ABCD.atlasv1.EFG"



def clear_settings_cache():
    get_terraform_settings.cache_clear()


@fixture
def clear_get_settings_cache():
    clear_settings_cache()  # Clearing the function cache before
    yield
    clear_settings_cache()  # Clearing the function cache after


@fixture
def client() -> TestClient:
    yield TestClient(app)


@fixture(scope="session")
def faker():
    return Faker()


@fixture(autouse=True)
def init_env_file(clear_get_settings_cache, terraform_token, terraform_url):
    os.environ["TERRAFORM_TOKEN"] = terraform_token
    os.environ["TERRAFORM_URL"] = terraform_url
    yield

