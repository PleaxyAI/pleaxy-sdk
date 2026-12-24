from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.unlink_credit_request_credit_note_result import (
    UnlinkCreditRequestCreditNoteResult,
)
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
    credit_note_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/credit-requests/{credit_request_id}/credit-notes/{credit_note_id}".format(
            credit_request_id=quote(str(credit_request_id), safe=""),
            credit_note_id=quote(str(credit_note_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | UnlinkCreditRequestCreditNoteResult:
    if response.status_code == 200:
        response_200 = UnlinkCreditRequestCreditNoteResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | UnlinkCreditRequestCreditNoteResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_request_id: str,
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | UnlinkCreditRequestCreditNoteResult]:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | UnlinkCreditRequestCreditNoteResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        credit_note_id=credit_note_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_request_id: str,
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | UnlinkCreditRequestCreditNoteResult | None:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | UnlinkCreditRequestCreditNoteResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        credit_note_id=credit_note_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | UnlinkCreditRequestCreditNoteResult]:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | UnlinkCreditRequestCreditNoteResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        credit_note_id=credit_note_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_request_id: str,
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | UnlinkCreditRequestCreditNoteResult | None:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | UnlinkCreditRequestCreditNoteResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            credit_note_id=credit_note_id,
            client=client,
        )
    ).parsed
