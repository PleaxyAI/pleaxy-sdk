from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.unlink_credit_request_credit_note_result import (
    UnlinkCreditRequestCreditNoteResult,
)
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
    credit_note_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "delete",
        "url": "/credit-requests/{credit_request_id}/credit-notes/{credit_note_id}".format(
            credit_request_id=credit_request_id,
            credit_note_id=credit_note_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[UnlinkCreditRequestCreditNoteResult]:
    if response.status_code == 200:
        response_200 = UnlinkCreditRequestCreditNoteResult.from_dict(response.json())

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[UnlinkCreditRequestCreditNoteResult]:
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
    client: Union[AuthenticatedClient, Client],
) -> Response[UnlinkCreditRequestCreditNoteResult]:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UnlinkCreditRequestCreditNoteResult]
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
    client: Union[AuthenticatedClient, Client],
) -> Optional[UnlinkCreditRequestCreditNoteResult]:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UnlinkCreditRequestCreditNoteResult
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
    client: Union[AuthenticatedClient, Client],
) -> Response[UnlinkCreditRequestCreditNoteResult]:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UnlinkCreditRequestCreditNoteResult]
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
    client: Union[AuthenticatedClient, Client],
) -> Optional[UnlinkCreditRequestCreditNoteResult]:
    """[Buyer] Take a linked credit note off the request.

    Args:
        credit_request_id (str):
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UnlinkCreditRequestCreditNoteResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            credit_note_id=credit_note_id,
            client=client,
        )
    ).parsed
