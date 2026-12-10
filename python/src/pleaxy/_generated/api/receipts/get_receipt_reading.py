from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.receipt_reading_view import ReceiptReadingView
from ...types import Response


def _get_kwargs(
    po_id: str,
    file_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/purchase-orders/{po_id}/receipts/uploads/{file_id}/reading".format(
            po_id=po_id,
            file_id=file_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[ReceiptReadingView]:
    if response.status_code == 200:
        response_200 = ReceiptReadingView.from_dict(response.json())

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ReceiptReadingView]:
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
    client: Union[AuthenticatedClient, Client],
) -> Response[ReceiptReadingView]:
    """[Buyer] A delivery note's reading: its status and, once ready, what the document says was delivered
    (every value with the page and words it came from), the order line each delivered line fills, the
    suggested receipt lines (never more than is left to receive) and warnings for the person to check.

    Args:
        po_id (str):
        file_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ReceiptReadingView]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        file_id=file_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    file_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[ReceiptReadingView]:
    """[Buyer] A delivery note's reading: its status and, once ready, what the document says was delivered
    (every value with the page and words it came from), the order line each delivered line fills, the
    suggested receipt lines (never more than is left to receive) and warnings for the person to check.

    Args:
        po_id (str):
        file_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ReceiptReadingView
    """

    return sync_detailed(
        po_id=po_id,
        file_id=file_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    file_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[ReceiptReadingView]:
    """[Buyer] A delivery note's reading: its status and, once ready, what the document says was delivered
    (every value with the page and words it came from), the order line each delivered line fills, the
    suggested receipt lines (never more than is left to receive) and warnings for the person to check.

    Args:
        po_id (str):
        file_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ReceiptReadingView]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        file_id=file_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    file_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[ReceiptReadingView]:
    """[Buyer] A delivery note's reading: its status and, once ready, what the document says was delivered
    (every value with the page and words it came from), the order line each delivered line fills, the
    suggested receipt lines (never more than is left to receive) and warnings for the person to check.

    Args:
        po_id (str):
        file_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ReceiptReadingView
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            file_id=file_id,
            client=client,
        )
    ).parsed
