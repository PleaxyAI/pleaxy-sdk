from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.focus_issuer_view import FocusIssuerView
from ...models.map_focus_issuer_input import MapFocusIssuerInput
from ...types import Response


def _get_kwargs(
    issuer: str,
    *,
    body: MapFocusIssuerInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/focus-sources/issuers/{issuer}".format(
            issuer=quote(str(issuer), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | list[FocusIssuerView]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = FocusIssuerView.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | list[FocusIssuerView]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    issuer: str,
    *,
    client: AuthenticatedClient | Client,
    body: MapFocusIssuerInput,
) -> Response[ApiError | list[FocusIssuerView]]:
    """[Buyer] Map a FOCUS invoice issuer to one of the workspace's suppliers (supplierConnectionId), or
    forget the mapping (null). 'edit' on invoices.

    Args:
        issuer (str):
        body (MapFocusIssuerInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[FocusIssuerView]]
    """

    kwargs = _get_kwargs(
        issuer=issuer,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    issuer: str,
    *,
    client: AuthenticatedClient | Client,
    body: MapFocusIssuerInput,
) -> ApiError | list[FocusIssuerView] | None:
    """[Buyer] Map a FOCUS invoice issuer to one of the workspace's suppliers (supplierConnectionId), or
    forget the mapping (null). 'edit' on invoices.

    Args:
        issuer (str):
        body (MapFocusIssuerInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[FocusIssuerView]
    """

    return sync_detailed(
        issuer=issuer,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    issuer: str,
    *,
    client: AuthenticatedClient | Client,
    body: MapFocusIssuerInput,
) -> Response[ApiError | list[FocusIssuerView]]:
    """[Buyer] Map a FOCUS invoice issuer to one of the workspace's suppliers (supplierConnectionId), or
    forget the mapping (null). 'edit' on invoices.

    Args:
        issuer (str):
        body (MapFocusIssuerInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[FocusIssuerView]]
    """

    kwargs = _get_kwargs(
        issuer=issuer,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    issuer: str,
    *,
    client: AuthenticatedClient | Client,
    body: MapFocusIssuerInput,
) -> ApiError | list[FocusIssuerView] | None:
    """[Buyer] Map a FOCUS invoice issuer to one of the workspace's suppliers (supplierConnectionId), or
    forget the mapping (null). 'edit' on invoices.

    Args:
        issuer (str):
        body (MapFocusIssuerInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[FocusIssuerView]
    """

    return (
        await asyncio_detailed(
            issuer=issuer,
            client=client,
            body=body,
        )
    ).parsed
