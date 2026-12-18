"""
Test module of /terraform/.../runs endpoints
"""
from fastapi import status


def test_apply_run(
    faker,
    mock_tfe_connector_apply_run,
    client
):
    run_id = faker.word()
    comment = faker.sentence()

    response = client.post(
        f"/terraform/runs/{run_id}/apply",
        json={"comment": comment}
    )

    assert response.status_code == status.HTTP_202_ACCEPTED
    mock_tfe_connector_apply_run.assert_called_with(
        run_id=run_id,
        comment=comment
    )


def test_apply_run_without_body(
    faker,
    mock_tfe_connector_apply_run,
    client
):
    """
    Regression test:
    - apply endpoint must accept POST with no JSON body
    - FastAPI must not return 422
    """
    run_id = faker.word()

    response = client.post(
        f"/terraform/runs/{run_id}/apply"
    )

    assert response.status_code == status.HTTP_202_ACCEPTED
    mock_tfe_connector_apply_run.assert_called_with(
        run_id=run_id,
        comment=None
    )


def test_cancel_run(
    faker,
    mock_tfe_connector_cancel_run,
    client
):
    run_id = faker.word()
    comment = faker.sentence()

    response = client.post(
        f"/terraform/runs/{run_id}/cancel",
        json={"comment": comment}
    )

    assert response.status_code == status.HTTP_202_ACCEPTED
    mock_tfe_connector_cancel_run.assert_called_with(
        run_id=run_id,
        comment=comment
    )