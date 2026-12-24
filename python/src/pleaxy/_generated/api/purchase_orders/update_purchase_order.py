from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.purchase_order import PurchaseOrder
from ...models.update_purchase_order_input import UpdatePurchaseOrderInput
from ...types import Response


def _get_kwargs(
    po_id: str,
    *,
    body: UpdatePurchaseOrderInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/purchase-orders/{po_id}".format(
            po_id=quote(str(po_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PurchaseOrder:
    if response.status_code == 200:
        response_200 = PurchaseOrder.from_dict(response.json())

        return response_200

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
    body: UpdatePurchaseOrderInput,
) -> Response[ApiError | PurchaseOrder]:
    """[Buyer] Update a purchase order's bookkeeping metadata - not available once it's
    closed/canceled/paid

    Args:
        po_id (str):
        body (UpdatePurchaseOrderInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PurchaseOrder]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdatePurchaseOrderInput,
) -> ApiError | PurchaseOrder | None:
    """[Buyer] Update a purchase order's bookkeeping metadata - not available once it's
    closed/canceled/paid

    Args:
        po_id (str):
        body (UpdatePurchaseOrderInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PurchaseOrder
    """

    return sync_detailed(
        po_id=po_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdatePurchaseOrderInput,
) -> Response[ApiError | PurchaseOrder]:
    """[Buyer] Update a purchase order's bookkeeping metadata - not available once it's
    closed/canceled/paid

    Args:
        po_id (str):
        body (UpdatePurchaseOrderInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PurchaseOrder]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdatePurchaseOrderInput,
) -> ApiError | PurchaseOrder | None:
    """[Buyer] Update a purchase order's bookkeeping metadata - not available once it's
    closed/canceled/paid

    Args:
        po_id (str):
        body (UpdatePurchaseOrderInput):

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
            body=body,
        )
    ).parsed
