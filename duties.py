"""Development tasks."""

import contextlib
import os
import sys
from datetime import datetime
from pathlib import Path

from duty import duty

PY_SRC_PATHS = (Path(_) for _ in ("src", "tests", "duties.py", "run.py"))
PY_SRC_LIST = tuple(str(_) for _ in PY_SRC_PATHS)
PY_SRC = " ".join(PY_SRC_LIST)
CI = os.environ.get("PYTB_CI", "false") == "true"
WINDOWS = os.name == "nt"
PTY = not WINDOWS and not CI


@contextlib.contextmanager
def cd(directory):
    """
    Change directory with a context manager.

    Arguments:
        directory: The directory to go into.

    Yields:
        Nothing.
    """
    old_directory = os.getcwd()
    os.chdir(os.path.expanduser(directory))
    try:
        yield
    finally:
        os.chdir(old_directory)


@duty()
def changelog(ctx):
    """
    Update the changelog in-place with latest commits.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run(
        [
            "pytb-scripts",
            "update-changelog",
            "CHANGELOG.md",
            "<!-- insertion marker -->",
            r"^## \[v?(?P<version>[^\]]+)",
        ],
        title="Updating changelog",
        pty=PTY,
    )


@duty(pre=["check_quality", "check_types", "check_docs", "check_security"])
def check(ctx):  # noqa: W0613 (no use for the ctx argument)
    """
    Check it all!

    Arguments:
        ctx: The context instance (passed automatically).
    """  # noqa: D400 (exclamation mark is funnier)


@duty()
def check_quality(ctx):
    """
    Check the code quality.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run(f"flake8 --config=config/flake8.ini {PY_SRC}", title="Checking code quality", pty=PTY)


@duty()
def check_security(
    ctx,
    stdin: bool = False,
    strictness="fail on no data",
    strategy="production",
):
    """
    Check for vulnerabilities in dependencies or dependency confusion.

    Arguments:
        ctx: The context instance (passed automatically).
        stdin: Whether to read dependencies from standard input.
        strictness: Strictness level for the library validation check
            Choices are: 'fail on no data', 'fail on in progress', 'fail on rejected'.
            Default is 'fail on no data'.
        strategy: Strategy telling which dependencies should be validated (more than just monitored).
            Choices are: 'production', and 'all'. Default is 'production'.
    """
    from r_pytb.security_checks import Dependency, check_confusion, check_validation, get_dependencies

    internal_packages = [Dependency("r-cmpe-cmpe")]
    external_packages = []
    for lib in get_dependencies(stdin=stdin):
        if lib.is_internal:
            internal_packages.append(lib)
        else:
            external_packages.append(lib)

    ctx.run(check_confusion, args=[internal_packages], title="Checking absence of dependency confusion", pty=PTY)
    ctx.run(
        check_validation,
        kwargs={
            "project": "cmpe_api_proxy",
            "app_code": "CMPE_API_PROXY",
            "team": "3P30",
            "dependencies": external_packages,
            "strictness": strictness,
            "strategy": strategy,
        },
        title="Checking validation of libraries",
        pty=PTY,
        nofail=True,
    )


@duty()
def check_docs(ctx):
    """
    Check if the documentation builds correctly.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    Path("htmlcov").mkdir(parents=True, exist_ok=True)
    Path("htmlcov/index.html").touch(exist_ok=True)
    ctx.run("mkdocs build -s", title="Building documentation", pty=PTY)


@duty()
def check_types(ctx):  # noqa: WPS231
    """
    Check that the code is correctly typed.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run(
        "mypy src",
        title="Type-checking",
        pty=PTY,
    )


@duty(silent=True)
def clean(ctx):
    """
    Delete temporary files.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run("rm -rf .coverage*")
    ctx.run("rm -rf .mypy_cache")
    ctx.run("rm -rf .pytest_cache")
    ctx.run("rm -rf build")
    ctx.run("rm -rf dist")
    ctx.run("rm -rf htmlcov")
    ctx.run("rm -rf pip-wheel-metadata")
    ctx.run("rm -rf site")
    ctx.run("find . -type d -name __pycache__ | xargs rm -rf")
    ctx.run("find . -name '*.rej' -delete")


@duty(silent=True)
def coverage(ctx):
    """
    Report coverage as text and HTML.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run("coverage combine", nofail=True)
    ctx.run("coverage report --rcfile=config/coverage.ini", capture=False)
    ctx.run("coverage html --rcfile=config/coverage.ini")
    ctx.run("coverage json --rcfile=config/coverage.ini")


@duty()
def docs(ctx):
    """
    Build the documentation locally.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run("mkdocs build", title="Building documentation")


@duty()
def docs_serve(ctx, host="127.0.0.1", port=8000):
    """
    Serve the documentation (localhost:8000).

    Arguments:
        ctx: The context instance (passed automatically).
        host: The host to serve the docs from.
        port: The port to serve the docs on.
    """
    ctx.run(f"mkdocs serve -a {host}:{port}", title="Serving documentation", capture=False)


@duty()
def format(ctx):  # noqa: W0622 (we don't mind shadowing the format builtin)
    """
    Run formatting tools on the code.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run(
        f"autoflake -ir --exclude tests/fixtures --remove-all-unused-imports {PY_SRC}",
        title="Removing unused imports",
        pty=PTY,
    )
    ctx.run(f"isort {PY_SRC}", title="Ordering imports", pty=PTY)
    ctx.run(f"black {PY_SRC}", title="Formatting code", pty=PTY)


@duty()
def export_api_docs(ctx):
    """
    Export the API docs in a standalone HTML file.

    Arguments:
        ctx: The context instance (passed automatically).
    """
    ctx.run(
        "pytb-scripts fastapi-export-docs r-cmpe-cmpe app:app",
        title="Exporting API docs in a standalone HTML file",
    )


@duty()
def export_api_spec(ctx):
    """
    Export the OpenAPI specification in a JSON file.

    Arguments:
        ctx: The context instance (passed automatically).
    """

    def export_spec():  # noqa: WPS430
        import json

        from app import app

        with open("openapi.json", "w") as fd:
            fd.write(json.dumps(app.openapi(), indent=2))

    ctx.run(export_spec, title="Exporting OpenAPI specification in openapi.json")


@duty()
def loadtest(ctx, host="http://127.0.0.1", port=8080, users=10, hatch_rate=2, run_time="5m", csv=None):
    """
    Start a load test in the terminal.

    Arguments:
        ctx: The context instance (passed automatically).
        host: The server to target.
        port: The port to target.
        users: The number of users to simulate.
        hatch_rate: The rate at which the users number is growing.
        run_time: The total run time of the load test.
        csv: The path to the result CSV file (defaults to file with date).
    """
    Path("loadtests").mkdir(exist_ok=True)
    if csv is None:
        csv = "loadtests/loadtest-" + datetime.now().strftime("%Y-%m-%d-%H-%M-%S")  # noqa: WPS323 (%-formatting)

    ctx.run(
        [
            "locust",
            "-f",
            "tests/loadtesting.py",
            "--headless",
            f"-H{host}:{port}",
            f"-u{users}",
            f"-r{hatch_rate}",
            f"-t{run_time}",
            "--csv",
            csv,
        ],
        capture=False,
    )


@duty(capture=False)
def loadtest_webui(ctx, host="http://127.0.0.1", port=8080, webhost="127.0.0.1", webport=8100):
    """
    Start a load test with the Web UI.

    Arguments:
        ctx: The context instance (passed automatically).
        host: The server to target.
        port: The port to target.
        webhost: The host on which to serve the web UI.
        webport: The port on which to serve the web UI.
    """
    target = f"-H {host}:{port}"
    webui = f"--web-host {webhost} --web-port {webport}"
    ctx.run(f"locust -f tests/loadtesting.py {target} {webui}")


@duty()
def release(ctx, version):
    """
    Release a new API Docker image.

    You must pass the new API version with `version=X.Y.Z`.

    Arguments:
        ctx: The context instance (passed automatically).
        version: The API and Docker image version.
    """
    ctx.run("git add pyproject.toml Dockerfile CHANGELOG.md", title="Staging files", pty=PTY)
    ctx.run(["git", "commit", "-m", f"chore: Prepare release {version}"], title="Committing changes", pty=PTY)
    ctx.run(f"git tag {version}", title="Tagging commit", pty=PTY)
    ctx.run("git push", title="Pushing commits", pty=False)
    ctx.run("git push --tags", title="Pushing tags", pty=False)


@duty()
def run(ctx, host: str = "127.0.0.1", port: int = 8080):
    """
    Run the FastAPI application (localhost:8080).

    You can change the host and port with, for example,
    `host=0.0.0.0 port=6000`.

    Arguments:
        ctx: The context instance (passed automatically).
        host: The host to serve on.
        port: The port to serve on.
    """
    sys.path.append(os.path.dirname(__file__))
    from run import run as runserver

    ctx.run(runserver, kwargs={"reload": True, "host": host, "port": port}, capture=False, pty=PTY, silent=True)


@duty()
def test(ctx, match=""):
    """
    Run the test suite.

    Arguments:
        ctx: The context instance (passed automatically).
        match: A pytest expression to filter selected tests.
    """
    py_version = f"{sys.version_info.major}{sys.version_info.minor}"
    os.environ["COVERAGE_FILE"] = f".coverage.{py_version}"
    ctx.run(
        ["pytest", "-c", "config/pytest.ini", "-n", "auto", "-k", match, "tests"],
        title="Running tests",
        pty=PTY,
    )
