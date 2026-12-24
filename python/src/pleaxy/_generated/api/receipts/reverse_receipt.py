from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.reverse_receipt_input import ReverseReceiptInput
from ...models.reverse_receipt_result import ReverseReceiptResult
from ...types import Response


def _get_kwargs(
    po_id: str,
    receipt_id: str,
    *,
    body: ReverseReceiptInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/purchase-orders/{po_id}/receipts/{receipt_id}/reverse".format(
            po_id=quote(str(po_id), safe=""),
            receipt_id=quote(str(receipt_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ReverseReceiptResult:
    if response.status_code == 201:
        response_201 = ReverseReceiptResult.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ReverseReceiptResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    receipt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReverseReceiptInput,
) -> Response[ApiError | ReverseReceiptResult]:
    """[Buyer] Reverse an approved receipt, with a reason: it stays on the order, marked reversed, and
    stops counting as received. Refused while approved or paid invoices already billed more on a line
    than would be left.

    Args:
        po_id (str):
        receipt_id (str):
        body (ReverseReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ReverseReceiptResult]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        receipt_id=receipt_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    receipt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReverseReceiptInput,
) -> ApiError | ReverseReceiptResult | None:
    """[Buyer] Reverse an approved receipt, with a reason: it stays on the order, marked reversed, and
    stops counting as received. Refused while approved or paid invoices already billed more on a line
    than would be left.

    Args:
        po_id (str):
        receipt_id (str):
        body (ReverseReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ReverseReceiptResult
    """

    return sync_detailed(
        po_id=po_id,
        receipt_id=receipt_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    receipt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReverseReceiptInput,
) -> Response[ApiError | ReverseReceiptResult]:
    """[Buyer] Reverse an approved receipt, with a reason: it stays on the order, marked reversed, and
    stops counting as received. Refused while approved or paid invoices already billed more on a line
    than would be left.

    Args:
        po_id (str):
        receipt_id (str):
        body (ReverseReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ReverseReceiptResult]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        receipt_id=receipt_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    receipt_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReverseReceiptInput,
) -> ApiError | ReverseReceiptResult | None:
    """[Buyer] Reverse an approved receipt, with a reason: it stays on the order, marked reversed, and
    stops counting as received. Refused while approved or paid invoices already billed more on a line
    than would be left.

    Args:
        po_id (str):
        receipt_id (str):
        body (ReverseReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ReverseReceiptResult
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            receipt_id=receipt_id,
            client=client,
            body=body,
        )
    ).parsed
