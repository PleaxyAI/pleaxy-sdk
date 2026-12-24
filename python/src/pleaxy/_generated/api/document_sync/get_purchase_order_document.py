from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.get_purchase_order_document_format import (
    GetPurchaseOrderDocumentFormat,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    *,
    format_: GetPurchaseOrderDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/purchase-orders/{po_id}/document".format(
            po_id=quote(str(po_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError:
    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError]:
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
    format_: GetPurchaseOrderDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> Response[ApiError]:
    """[Both] An issued purchase order as a document another system takes in: ?format=cxml (the default: a
    cXML OrderRequest, type new, update from version 2, delete once canceled) or ?format=ubl (a UBL 2.1
    Order, or an OrderCancellation once canceled). The supplier's copy whoever asks, as
    GetPurchaseOrderPdf. Takes the same ?buyer= as GetPurchaseOrder. 409 ORDER_NOT_ISSUED for a draft,
    an order in approval or a rejected one.

    Args:
        po_id (str):
        format_ (GetPurchaseOrderDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        format_=format_,
        buyer=buyer,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetPurchaseOrderDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> ApiError | None:
    """[Both] An issued purchase order as a document another system takes in: ?format=cxml (the default: a
    cXML OrderRequest, type new, update from version 2, delete once canceled) or ?format=ubl (a UBL 2.1
    Order, or an OrderCancellation once canceled). The supplier's copy whoever asks, as
    GetPurchaseOrderPdf. Takes the same ?buyer= as GetPurchaseOrder. 409 ORDER_NOT_ISSUED for a draft,
    an order in approval or a rejected one.

    Args:
        po_id (str):
        format_ (GetPurchaseOrderDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError
    """

    return sync_detailed(
        po_id=po_id,
        client=client,
        format_=format_,
        buyer=buyer,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetPurchaseOrderDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> Response[ApiError]:
    """[Both] An issued purchase order as a document another system takes in: ?format=cxml (the default: a
    cXML OrderRequest, type new, update from version 2, delete once canceled) or ?format=ubl (a UBL 2.1
    Order, or an OrderCancellation once canceled). The supplier's copy whoever asks, as
    GetPurchaseOrderPdf. Takes the same ?buyer= as GetPurchaseOrder. 409 ORDER_NOT_ISSUED for a draft,
    an order in approval or a rejected one.

    Args:
        po_id (str):
        format_ (GetPurchaseOrderDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        format_=format_,
        buyer=buyer,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetPurchaseOrderDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> ApiError | None:
    """[Both] An issued purchase order as a document another system takes in: ?format=cxml (the default: a
    cXML OrderRequest, type new, update from version 2, delete once canceled) or ?format=ubl (a UBL 2.1
    Order, or an OrderCancellation once canceled). The supplier's copy whoever asks, as
    GetPurchaseOrderPdf. Takes the same ?buyer= as GetPurchaseOrder. 409 ORDER_NOT_ISSUED for a draft,
    an order in approval or a rejected one.

    Args:
        po_id (str):
        format_ (GetPurchaseOrderDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            client=client,
            format_=format_,
            buyer=buyer,
        )
    ).parsed
