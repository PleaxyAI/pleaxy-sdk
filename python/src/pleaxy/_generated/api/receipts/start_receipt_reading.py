from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.receipt_reading_view import ReceiptReadingView
from ...models.start_receipt_reading_input import StartReceiptReadingInput
from ...types import Response


def _get_kwargs(
    po_id: str,
    file_id: str,
    *,
    body: StartReceiptReadingInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/purchase-orders/{po_id}/receipts/uploads/{file_id}/reading".format(
            po_id=quote(str(po_id), safe=""),
            file_id=quote(str(file_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ReceiptReadingView:
    if response.status_code == 201:
        response_201 = ReceiptReadingView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ReceiptReadingView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StartReceiptReadingInput,
) -> Response[ApiError | ReceiptReadingView]:
    """[Buyer] Have Pleaxy read a delivery note, packing slip or signed timesheet uploaded through
    RequestReceiptUpload, against the order's lines. Poll GetReceiptReading until it is `ready` or
    `failed`. It suggests lines and a date for the receipt; nothing is received until a person saves one
    with CreateReceipt. One reading per file: a finished one is returned again, a failed one is read
    again. Who may: as for CreateReceipt.

    Args:
        po_id (str):
        file_id (str):
        body (StartReceiptReadingInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ReceiptReadingView]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        file_id=file_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StartReceiptReadingInput,
) -> ApiError | ReceiptReadingView | None:
    """[Buyer] Have Pleaxy read a delivery note, packing slip or signed timesheet uploaded through
    RequestReceiptUpload, against the order's lines. Poll GetReceiptReading until it is `ready` or
    `failed`. It suggests lines and a date for the receipt; nothing is received until a person saves one
    with CreateReceipt. One reading per file: a finished one is returned again, a failed one is read
    again. Who may: as for CreateReceipt.

    Args:
        po_id (str):
        file_id (str):
        body (StartReceiptReadingInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ReceiptReadingView
    """

    return sync_detailed(
        po_id=po_id,
        file_id=file_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StartReceiptReadingInput,
) -> Response[ApiError | ReceiptReadingView]:
    """[Buyer] Have Pleaxy read a delivery note, packing slip or signed timesheet uploaded through
    RequestReceiptUpload, against the order's lines. Poll GetReceiptReading until it is `ready` or
    `failed`. It suggests lines and a date for the receipt; nothing is received until a person saves one
    with CreateReceipt. One reading per file: a finished one is returned again, a failed one is read
    again. Who may: as for CreateReceipt.

    Args:
        po_id (str):
        file_id (str):
        body (StartReceiptReadingInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ReceiptReadingView]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        file_id=file_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    file_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: StartReceiptReadingInput,
) -> ApiError | ReceiptReadingView | None:
    """[Buyer] Have Pleaxy read a delivery note, packing slip or signed timesheet uploaded through
    RequestReceiptUpload, against the order's lines. Poll GetReceiptReading until it is `ready` or
    `failed`. It suggests lines and a date for the receipt; nothing is received until a person saves one
    with CreateReceipt. One reading per file: a finished one is returned again, a failed one is read
    again. Who may: as for CreateReceipt.

    Args:
        po_id (str):
        file_id (str):
        body (StartReceiptReadingInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ReceiptReadingView
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            file_id=file_id,
            client=client,
            body=body,
        )
    ).parsed
