from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.sync_event_page import SyncEventPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    after: str | Unset = UNSET,
    limit: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["after"] = after

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sync/events",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SyncEventPage:
    if response.status_code == 200:
        response_200 = SyncEventPage.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SyncEventPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    limit: str | Unset = UNSET,
) -> Response[ApiError | SyncEventPage]:
    """[Both] What changed, oldest first, to keep another system in step: { events: [{ id, at, type,
    documentType, documentId, buyerWorkspaceId? }], nextCursor, hasMore }. A supplier gets
    purchase_order.issued|changed|canceled|rejected,
    invoice.received|approved|rejected|paid|payment_withdrawn|remittance_sent|credit_applied,
    invoice.updated (the buyer holds the invoice for review, or the hold is over: GetInvoiceStatus says
    which) and credit_note.accepted|rejected; a buyer gets invoice.received and credit_note.received (a
    supplier sent one), invoice.updated (an approval step approved it, including an automatic approval,
    it was rejected, or its supplier confirmed bank details or reported it), invoice.payment (a payment
    was recorded or withdrawn, credit or a zero amount settled it, or a payment through Pleaxy
    succeeded, failed or was released: read GetInvoiceRemittance), purchase_order.updated (approved,
    rejected or canceled), and purchase_order.confirmed / purchase_order.shipped (the supplier confirmed
    or shipped against it: read GetPurchaseOrderFulfillment). An event names the document only: read it
    with GetPurchaseOrder, GetPurchaseOrderDocument, GetInvoiceStatus or GetInvoiceRemittance (pass
    buyerWorkspaceId as ?buyer=). Pass nextCursor back as ?after= on the next call; call again at once
    while hasMore is true. ?limit= 1-500 (default 100). Events are kept 30 days and delivered at least
    once; the newest 5 seconds wait for the next call. A buyer sees only the document types its
    procurement role can view.

    Args:
        after (str | Unset):
        limit (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SyncEventPage]
    """

    kwargs = _get_kwargs(
        after=after,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    limit: str | Unset = UNSET,
) -> ApiError | SyncEventPage | None:
    """[Both] What changed, oldest first, to keep another system in step: { events: [{ id, at, type,
    documentType, documentId, buyerWorkspaceId? }], nextCursor, hasMore }. A supplier gets
    purchase_order.issued|changed|canceled|rejected,
    invoice.received|approved|rejected|paid|payment_withdrawn|remittance_sent|credit_applied,
    invoice.updated (the buyer holds the invoice for review, or the hold is over: GetInvoiceStatus says
    which) and credit_note.accepted|rejected; a buyer gets invoice.received and credit_note.received (a
    supplier sent one), invoice.updated (an approval step approved it, including an automatic approval,
    it was rejected, or its supplier confirmed bank details or reported it), invoice.payment (a payment
    was recorded or withdrawn, credit or a zero amount settled it, or a payment through Pleaxy
    succeeded, failed or was released: read GetInvoiceRemittance), purchase_order.updated (approved,
    rejected or canceled), and purchase_order.confirmed / purchase_order.shipped (the supplier confirmed
    or shipped against it: read GetPurchaseOrderFulfillment). An event names the document only: read it
    with GetPurchaseOrder, GetPurchaseOrderDocument, GetInvoiceStatus or GetInvoiceRemittance (pass
    buyerWorkspaceId as ?buyer=). Pass nextCursor back as ?after= on the next call; call again at once
    while hasMore is true. ?limit= 1-500 (default 100). Events are kept 30 days and delivered at least
    once; the newest 5 seconds wait for the next call. A buyer sees only the document types its
    procurement role can view.

    Args:
        after (str | Unset):
        limit (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SyncEventPage
    """

    return sync_detailed(
        client=client,
        after=after,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    limit: str | Unset = UNSET,
) -> Response[ApiError | SyncEventPage]:
    """[Both] What changed, oldest first, to keep another system in step: { events: [{ id, at, type,
    documentType, documentId, buyerWorkspaceId? }], nextCursor, hasMore }. A supplier gets
    purchase_order.issued|changed|canceled|rejected,
    invoice.received|approved|rejected|paid|payment_withdrawn|remittance_sent|credit_applied,
    invoice.updated (the buyer holds the invoice for review, or the hold is over: GetInvoiceStatus says
    which) and credit_note.accepted|rejected; a buyer gets invoice.received and credit_note.received (a
    supplier sent one), invoice.updated (an approval step approved it, including an automatic approval,
    it was rejected, or its supplier confirmed bank details or reported it), invoice.payment (a payment
    was recorded or withdrawn, credit or a zero amount settled it, or a payment through Pleaxy
    succeeded, failed or was released: read GetInvoiceRemittance), purchase_order.updated (approved,
    rejected or canceled), and purchase_order.confirmed / purchase_order.shipped (the supplier confirmed
    or shipped against it: read GetPurchaseOrderFulfillment). An event names the document only: read it
    with GetPurchaseOrder, GetPurchaseOrderDocument, GetInvoiceStatus or GetInvoiceRemittance (pass
    buyerWorkspaceId as ?buyer=). Pass nextCursor back as ?after= on the next call; call again at once
    while hasMore is true. ?limit= 1-500 (default 100). Events are kept 30 days and delivered at least
    once; the newest 5 seconds wait for the next call. A buyer sees only the document types its
    procurement role can view.

    Args:
        after (str | Unset):
        limit (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SyncEventPage]
    """

    kwargs = _get_kwargs(
        after=after,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    after: str | Unset = UNSET,
    limit: str | Unset = UNSET,
) -> ApiError | SyncEventPage | None:
    """[Both] What changed, oldest first, to keep another system in step: { events: [{ id, at, type,
    documentType, documentId, buyerWorkspaceId? }], nextCursor, hasMore }. A supplier gets
    purchase_order.issued|changed|canceled|rejected,
    invoice.received|approved|rejected|paid|payment_withdrawn|remittance_sent|credit_applied,
    invoice.updated (the buyer holds the invoice for review, or the hold is over: GetInvoiceStatus says
    which) and credit_note.accepted|rejected; a buyer gets invoice.received and credit_note.received (a
    supplier sent one), invoice.updated (an approval step approved it, including an automatic approval,
    it was rejected, or its supplier confirmed bank details or reported it), invoice.payment (a payment
    was recorded or withdrawn, credit or a zero amount settled it, or a payment through Pleaxy
    succeeded, failed or was released: read GetInvoiceRemittance), purchase_order.updated (approved,
    rejected or canceled), and purchase_order.confirmed / purchase_order.shipped (the supplier confirmed
    or shipped against it: read GetPurchaseOrderFulfillment). An event names the document only: read it
    with GetPurchaseOrder, GetPurchaseOrderDocument, GetInvoiceStatus or GetInvoiceRemittance (pass
    buyerWorkspaceId as ?buyer=). Pass nextCursor back as ?after= on the next call; call again at once
    while hasMore is true. ?limit= 1-500 (default 100). Events are kept 30 days and delivered at least
    once; the newest 5 seconds wait for the next call. A buyer sees only the document types its
    procurement role can view.

    Args:
        after (str | Unset):
        limit (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SyncEventPage
    """

    return (
        await asyncio_detailed(
            client=client,
            after=after,
            limit=limit,
        )
    ).parsed
