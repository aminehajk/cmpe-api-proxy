"""
Module definition of various mock fixture
"""

from fastapi import Request
from pytest import fixture


@fixture
def mock_request(faker, mocker) -> Request:
    cls = mocker.patch("fastapi.Request", create=True)
    request = cls()
    yield request


@fixture
def mock_requests_delete(mocker):
    func = mocker.patch("requests.delete")
    yield func


@fixture
def mock_requests_get(mocker):
    func = mocker.patch("requests.get")
    yield func


@fixture
def mock_requests_patch(mocker):
    func = mocker.patch("requests.patch")
    yield func


@fixture
def mock_requests_post(mocker):
    func = mocker.patch("requests.post")
    yield func


@fixture
def mock_requests_put(mocker):
    func = mocker.patch("requests.put")
    yield func

