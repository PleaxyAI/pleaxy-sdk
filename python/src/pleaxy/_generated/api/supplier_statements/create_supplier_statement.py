from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_supplier_statement_input import CreateSupplierStatementInput
from ...models.supplier_statement_view import SupplierStatementView
from ...types import Response


def _get_kwargs(
    *,
    body: CreateSupplierStatementInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/supplier-statements",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SupplierStatementView:
    if response.status_code == 201:
        response_201 = SupplierStatementView.from_dict(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient | Client,
    body: CreateSupplierStatementInput,
) -> Response[ApiError | SupplierStatementView]:
    """[Buyer] Upload a supplier's statement of account as CSV and hold it against Pleaxy's invoices,
    credit notes and payments from that supplier. Returns the statement with a finding per line
    (matched, paid here, amount differs, not in Pleaxy, …) and per open document the statement leaves
    out. Changes no invoice.

    Args:
        body (CreateSupplierStatementInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SupplierStatementView]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSupplierStatementInput,
) -> ApiError | SupplierStatementView | None:
    """[Buyer] Upload a supplier's statement of account as CSV and hold it against Pleaxy's invoices,
    credit notes and payments from that supplier. Returns the statement with a finding per line
    (matched, paid here, amount differs, not in Pleaxy, …) and per open document the statement leaves
    out. Changes no invoice.

    Args:
        body (CreateSupplierStatementInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SupplierStatementView
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSupplierStatementInput,
) -> Response[ApiError | SupplierStatementView]:
    """[Buyer] Upload a supplier's statement of account as CSV and hold it against Pleaxy's invoices,
    credit notes and payments from that supplier. Returns the statement with a finding per line
    (matched, paid here, amount differs, not in Pleaxy, …) and per open document the statement leaves
    out. Changes no invoice.

    Args:
        body (CreateSupplierStatementInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SupplierStatementView]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSupplierStatementInput,
) -> ApiError | SupplierStatementView | None:
    """[Buyer] Upload a supplier's statement of account as CSV and hold it against Pleaxy's invoices,
    credit notes and payments from that supplier. Returns the statement with a finding per line
    (matched, paid here, amount differs, not in Pleaxy, …) and per open document the statement leaves
    out. Changes no invoice.

    Args:
        body (CreateSupplierStatementInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SupplierStatementView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
