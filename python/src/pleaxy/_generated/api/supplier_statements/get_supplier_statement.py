from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.supplier_statement_view import SupplierStatementView
from ...types import Response


def _get_kwargs(
    statement_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/supplier-statements/{statement_id}".format(
            statement_id=statement_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[SupplierStatementView]:
    if response.status_code == 200:
        response_200 = SupplierStatementView.from_dict(response.json())

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[SupplierStatementView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    statement_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[SupplierStatementView]:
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
        Response[SupplierStatementView]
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
    client: Union[AuthenticatedClient, Client],
) -> Optional[SupplierStatementView]:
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
        SupplierStatementView
    """

    return sync_detailed(
        statement_id=statement_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    statement_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[SupplierStatementView]:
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
        Response[SupplierStatementView]
    """

    kwargs = _get_kwargs(
        statement_id=statement_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    statement_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[SupplierStatementView]:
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
        SupplierStatementView
    """

    return (
        await asyncio_detailed(
            statement_id=statement_id,
            client=client,
        )
    ).parsed
