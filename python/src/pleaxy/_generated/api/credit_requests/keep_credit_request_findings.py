from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.keep_credit_request_findings_result import (
    KeepCreditRequestFindingsResult,
)
from ...models.keep_findings_input import KeepFindingsInput
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
    *,
    body: KeepFindingsInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/credit-requests/{credit_request_id}/findings".format(
            credit_request_id=quote(str(credit_request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | KeepCreditRequestFindingsResult:
    if response.status_code == 200:
        response_200 = KeepCreditRequestFindingsResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | KeepCreditRequestFindingsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepFindingsInput,
) -> Response[ApiError | KeepCreditRequestFindingsResult]:
    """[Buyer] A draft keeps only the findings named (findingKeys), at least one.

    Args:
        credit_request_id (str):
        body (KeepFindingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | KeepCreditRequestFindingsResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepFindingsInput,
) -> ApiError | KeepCreditRequestFindingsResult | None:
    """[Buyer] A draft keeps only the findings named (findingKeys), at least one.

    Args:
        credit_request_id (str):
        body (KeepFindingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | KeepCreditRequestFindingsResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepFindingsInput,
) -> Response[ApiError | KeepCreditRequestFindingsResult]:
    """[Buyer] A draft keeps only the findings named (findingKeys), at least one.

    Args:
        credit_request_id (str):
        body (KeepFindingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | KeepCreditRequestFindingsResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeepFindingsInput,
) -> ApiError | KeepCreditRequestFindingsResult | None:
    """[Buyer] A draft keeps only the findings named (findingKeys), at least one.

    Args:
        credit_request_id (str):
        body (KeepFindingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | KeepCreditRequestFindingsResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
            body=body,
        )
    ).parsed
