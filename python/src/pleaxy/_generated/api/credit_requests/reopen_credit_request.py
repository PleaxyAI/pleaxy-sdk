from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.reopen_credit_request_result import ReopenCreditRequestResult
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/credit-requests/{credit_request_id}/reopen".format(
            credit_request_id=quote(str(credit_request_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ReopenCreditRequestResult:
    if response.status_code == 201:
        response_201 = ReopenCreditRequestResult.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ReopenCreditRequestResult]:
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
) -> Response[ApiError | ReopenCreditRequestResult]:
    """[Buyer] Reopen a closed request: back to waiting for the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ReopenCreditRequestResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ReopenCreditRequestResult | None:
    """[Buyer] Reopen a closed request: back to waiting for the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ReopenCreditRequestResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ReopenCreditRequestResult]:
    """[Buyer] Reopen a closed request: back to waiting for the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ReopenCreditRequestResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ReopenCreditRequestResult | None:
    """[Buyer] Reopen a closed request: back to waiting for the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ReopenCreditRequestResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
        )
    ).parsed
