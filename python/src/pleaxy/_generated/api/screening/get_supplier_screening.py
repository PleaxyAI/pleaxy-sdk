from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.get_supplier_screening_result import GetSupplierScreeningResult
from ...types import Response


def _get_kwargs(
    connection_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/screening/suppliers/{connection_id}".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | GetSupplierScreeningResult:
    if response.status_code == 200:
        response_200 = GetSupplierScreeningResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | GetSupplierScreeningResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | GetSupplierScreeningResult]:
    """[Buyer] A supplier's sanctions screening: { enabled, screening? } with status
    clear|possible_match|confirmed_match, the names screened (subjects: its name, an earlier name, its
    bank accounts' payees), the list versions, and matches - each the listed entry it resembles (list,
    names, countries, programmes), the score, and its state open|dismissed|confirmed|closed with who
    decided and why.

    Args:
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetSupplierScreeningResult]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | GetSupplierScreeningResult | None:
    """[Buyer] A supplier's sanctions screening: { enabled, screening? } with status
    clear|possible_match|confirmed_match, the names screened (subjects: its name, an earlier name, its
    bank accounts' payees), the list versions, and matches - each the listed entry it resembles (list,
    names, countries, programmes), the score, and its state open|dismissed|confirmed|closed with who
    decided and why.

    Args:
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetSupplierScreeningResult
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | GetSupplierScreeningResult]:
    """[Buyer] A supplier's sanctions screening: { enabled, screening? } with status
    clear|possible_match|confirmed_match, the names screened (subjects: its name, an earlier name, its
    bank accounts' payees), the list versions, and matches - each the listed entry it resembles (list,
    names, countries, programmes), the score, and its state open|dismissed|confirmed|closed with who
    decided and why.

    Args:
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetSupplierScreeningResult]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | GetSupplierScreeningResult | None:
    """[Buyer] A supplier's sanctions screening: { enabled, screening? } with status
    clear|possible_match|confirmed_match, the names screened (subjects: its name, an earlier name, its
    bank accounts' payees), the list versions, and matches - each the listed entry it resembles (list,
    names, countries, programmes), the score, and its state open|dismissed|confirmed|closed with who
    decided and why.

    Args:
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetSupplierScreeningResult
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
        )
    ).parsed
