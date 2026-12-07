from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.reverse_receipt_input import ReverseReceiptInput
from ...models.reverse_receipt_result import ReverseReceiptResult
from ...types import Response


def _get_kwargs(
    po_id: str,
    receipt_id: str,
    *,
    body: ReverseReceiptInput,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/purchase-orders/{po_id}/receipts/{receipt_id}/reverse".format(
            po_id=po_id,
            receipt_id=receipt_id,
        ),
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[ReverseReceiptResult]:
    if response.status_code == 201:
        response_201 = ReverseReceiptResult.from_dict(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ReverseReceiptResult]:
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
    client: Union[AuthenticatedClient, Client],
    body: ReverseReceiptInput,
) -> Response[ReverseReceiptResult]:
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
        Response[ReverseReceiptResult]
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
    client: Union[AuthenticatedClient, Client],
    body: ReverseReceiptInput,
) -> Optional[ReverseReceiptResult]:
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
        ReverseReceiptResult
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
    client: Union[AuthenticatedClient, Client],
    body: ReverseReceiptInput,
) -> Response[ReverseReceiptResult]:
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
        Response[ReverseReceiptResult]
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
    client: Union[AuthenticatedClient, Client],
    body: ReverseReceiptInput,
) -> Optional[ReverseReceiptResult]:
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
        ReverseReceiptResult
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            receipt_id=receipt_id,
            client=client,
            body=body,
        )
    ).parsed
