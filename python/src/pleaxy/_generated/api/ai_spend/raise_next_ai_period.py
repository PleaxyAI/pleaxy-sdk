from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.purchase_order import PurchaseOrder
from ...types import Response


def _get_kwargs(
    po_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ai-spend/next-period/{po_id}".format(
            po_id=quote(str(po_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PurchaseOrder:
    if response.status_code == 201:
        response_201 = PurchaseOrder.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | PurchaseOrder]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | PurchaseOrder]:
    """[Buyer] Drafts the same order for the month after its lines': each AI line's quantity is the
    forecast from this month's usage so far (its own quantity when there is none yet), every other line
    as it is. Returns the draft purchase order; submitting it goes through the usual approval. 'create'
    on purchase orders.

    Args:
        po_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PurchaseOrder]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | PurchaseOrder | None:
    """[Buyer] Drafts the same order for the month after its lines': each AI line's quantity is the
    forecast from this month's usage so far (its own quantity when there is none yet), every other line
    as it is. Returns the draft purchase order; submitting it goes through the usual approval. 'create'
    on purchase orders.

    Args:
        po_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PurchaseOrder
    """

    return sync_detailed(
        po_id=po_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | PurchaseOrder]:
    """[Buyer] Drafts the same order for the month after its lines': each AI line's quantity is the
    forecast from this month's usage so far (its own quantity when there is none yet), every other line
    as it is. Returns the draft purchase order; submitting it goes through the usual approval. 'create'
    on purchase orders.

    Args:
        po_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PurchaseOrder]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | PurchaseOrder | None:
    """[Buyer] Drafts the same order for the month after its lines': each AI line's quantity is the
    forecast from this month's usage so far (its own quantity when there is none yet), every other line
    as it is. Returns the draft purchase order; submitting it goes through the usual approval. 'create'
    on purchase orders.

    Args:
        po_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PurchaseOrder
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            client=client,
        )
    ).parsed
