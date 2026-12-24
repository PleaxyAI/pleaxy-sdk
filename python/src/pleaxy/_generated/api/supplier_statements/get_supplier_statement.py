from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.supplier_statement_view import SupplierStatementView
from ...types import Response


def _get_kwargs(
    statement_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/supplier-statements/{statement_id}".format(
            statement_id=quote(str(statement_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SupplierStatementView:
    if response.status_code == 200:
        response_200 = SupplierStatementView.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SupplierStatementView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    statement_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | SupplierStatementView]:
    """[Buyer] One supplier statement, held against Pleaxy's records as they are now: a finding per line
    and per open document it leaves out, the two balances and how much of their difference the findings
    explain. One uploaded as a document says where its reading stands (`status`), with no lines until it
    is `ready`.

    Args:
        statement_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SupplierStatementView]
    """

    kwargs = _get_kwargs(
        statement_id=statement_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    statement_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | SupplierStatementView | None:
    """[Buyer] One supplier statement, held against Pleaxy's records as they are now: a finding per line
    and per open document it leaves out, the two balances and how much of their difference the findings
    explain. One uploaded as a document says where its reading stands (`status`), with no lines until it
    is `ready`.

    Args:
        statement_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SupplierStatementView
    """

    return sync_detailed(
        statement_id=statement_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    statement_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | SupplierStatementView]:
    """[Buyer] One supplier statement, held against Pleaxy's records as they are now: a finding per line
    and per open document it leaves out, the two balances and how much of their difference the findings
    explain. One uploaded as a document says where its reading stands (`status`), with no lines until it
    is `ready`.

    Args:
        statement_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SupplierStatementView]
    """

    kwargs = _get_kwargs(
        statement_id=statement_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    statement_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | SupplierStatementView | None:
    """[Buyer] One supplier statement, held against Pleaxy's records as they are now: a finding per line
    and per open document it leaves out, the two balances and how much of their difference the findings
    explain. One uploaded as a document says where its reading stands (`status`), with no lines until it
    is `ready`.

    Args:
        statement_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SupplierStatementView
    """

    return (
        await asyncio_detailed(
            statement_id=statement_id,
            client=client,
        )
    ).parsed
