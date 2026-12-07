from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.link_credit_note_input import LinkCreditNoteInput
from ...models.link_credit_request_credit_note_result import (
    LinkCreditRequestCreditNoteResult,
)
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
    *,
    body: LinkCreditNoteInput,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/credit-requests/{credit_request_id}/credit-notes".format(
            credit_request_id=credit_request_id,
        ),
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[LinkCreditRequestCreditNoteResult]:
    if response.status_code == 201:
        response_201 = LinkCreditRequestCreditNoteResult.from_dict(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[LinkCreditRequestCreditNoteResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: LinkCreditNoteInput,
) -> Response[LinkCreditRequestCreditNoteResult]:
    """[Buyer] Link a credit note the supplier sent in answer. A credit note answers one request. On a
    request that stands for an amount held back, the credit note must be accepted, and it takes the
    place of that amount on the invoice.

    Args:
        credit_request_id (str):
        body (LinkCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LinkCreditRequestCreditNoteResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: LinkCreditNoteInput,
) -> Optional[LinkCreditRequestCreditNoteResult]:
    """[Buyer] Link a credit note the supplier sent in answer. A credit note answers one request. On a
    request that stands for an amount held back, the credit note must be accepted, and it takes the
    place of that amount on the invoice.

    Args:
        credit_request_id (str):
        body (LinkCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LinkCreditRequestCreditNoteResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: LinkCreditNoteInput,
) -> Response[LinkCreditRequestCreditNoteResult]:
    """[Buyer] Link a credit note the supplier sent in answer. A credit note answers one request. On a
    request that stands for an amount held back, the credit note must be accepted, and it takes the
    place of that amount on the invoice.

    Args:
        credit_request_id (str):
        body (LinkCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LinkCreditRequestCreditNoteResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: LinkCreditNoteInput,
) -> Optional[LinkCreditRequestCreditNoteResult]:
    """[Buyer] Link a credit note the supplier sent in answer. A credit note answers one request. On a
    request that stands for an amount held back, the credit note must be accepted, and it takes the
    place of that amount on the invoice.

    Args:
        credit_request_id (str):
        body (LinkCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LinkCreditRequestCreditNoteResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
            body=body,
        )
    ).parsed
