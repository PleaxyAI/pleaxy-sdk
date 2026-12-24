from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.buyer_credit_note_view import BuyerCreditNoteView
from ...models.reject_credit_note_input import RejectCreditNoteInput
from ...types import Response


def _get_kwargs(
    credit_note_id: str,
    *,
    body: RejectCreditNoteInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/credit-notes/{credit_note_id}/reject".format(
            credit_note_id=quote(str(credit_note_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BuyerCreditNoteView:
    if response.status_code == 201:
        response_201 = BuyerCreditNoteView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | BuyerCreditNoteView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RejectCreditNoteInput,
) -> Response[ApiError | BuyerCreditNoteView]:
    """[Buyer] Reject a credit note waiting for acceptance, with a reason the supplier reads.

    Args:
        credit_note_id (str):
        body (RejectCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerCreditNoteView]
    """

    kwargs = _get_kwargs(
        credit_note_id=credit_note_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RejectCreditNoteInput,
) -> ApiError | BuyerCreditNoteView | None:
    """[Buyer] Reject a credit note waiting for acceptance, with a reason the supplier reads.

    Args:
        credit_note_id (str):
        body (RejectCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerCreditNoteView
    """

    return sync_detailed(
        credit_note_id=credit_note_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RejectCreditNoteInput,
) -> Response[ApiError | BuyerCreditNoteView]:
    """[Buyer] Reject a credit note waiting for acceptance, with a reason the supplier reads.

    Args:
        credit_note_id (str):
        body (RejectCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerCreditNoteView]
    """

    kwargs = _get_kwargs(
        credit_note_id=credit_note_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RejectCreditNoteInput,
) -> ApiError | BuyerCreditNoteView | None:
    """[Buyer] Reject a credit note waiting for acceptance, with a reason the supplier reads.

    Args:
        credit_note_id (str):
        body (RejectCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerCreditNoteView
    """

    return (
        await asyncio_detailed(
            credit_note_id=credit_note_id,
            client=client,
            body=body,
        )
    ).parsed
