from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    *,
    buyer: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/purchase-orders/{po_id}/pdf".format(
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
    buyer: str | Unset = UNSET,
) -> Response[ApiError]:
    """[Both] Get the purchase order as a PDF - the supplier's copy whoever asks (no cost center, budget
    owner, notes or approvals), to download, print or forward. Takes the same ?buyer= qualifier as
    GetPurchaseOrder. Send `Accept: application/pdf`, or the deployed API returns the body
    base64-encoded.

    Args:
        po_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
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
    buyer: str | Unset = UNSET,
) -> ApiError | None:
    """[Both] Get the purchase order as a PDF - the supplier's copy whoever asks (no cost center, budget
    owner, notes or approvals), to download, print or forward. Takes the same ?buyer= qualifier as
    GetPurchaseOrder. Send `Accept: application/pdf`, or the deployed API returns the body
    base64-encoded.

    Args:
        po_id (str):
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
        buyer=buyer,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> Response[ApiError]:
    """[Both] Get the purchase order as a PDF - the supplier's copy whoever asks (no cost center, budget
    owner, notes or approvals), to download, print or forward. Takes the same ?buyer= qualifier as
    GetPurchaseOrder. Send `Accept: application/pdf`, or the deployed API returns the body
    base64-encoded.

    Args:
        po_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        buyer=buyer,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> ApiError | None:
    """[Both] Get the purchase order as a PDF - the supplier's copy whoever asks (no cost center, budget
    owner, notes or approvals), to download, print or forward. Takes the same ?buyer= qualifier as
    GetPurchaseOrder. Send `Accept: application/pdf`, or the deployed API returns the body
    base64-encoded.

    Args:
        po_id (str):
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
            buyer=buyer,
        )
    ).parsed
