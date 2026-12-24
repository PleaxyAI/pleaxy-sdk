from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.close_credit_request_input import CloseCreditRequestInput
from ...models.close_credit_request_result import CloseCreditRequestResult
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
    *,
    body: CloseCreditRequestInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/credit-requests/{credit_request_id}/close".format(
            credit_request_id=quote(str(credit_request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CloseCreditRequestResult:
    if response.status_code == 201:
        response_201 = CloseCreditRequestResult.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | CloseCreditRequestResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CloseCreditRequestInput,
) -> Response[ApiError | CloseCreditRequestResult]:
    """[Buyer] Close a sent request as credited (needs a linked credit note; partly_credited when they
    cover less), declined (with the reason) or withdrawn. Closing one that stands for an amount held
    back releases what is still held: owed again on an unpaid invoice, or, for an invoice already paid
    without it, paid on the debit note named in debitNoteId or by the second payment recorded in
    payment.

    Args:
        credit_request_id (str):
        body (CloseCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CloseCreditRequestResult]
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
    client: AuthenticatedClient | Client,
    body: CloseCreditRequestInput,
) -> ApiError | CloseCreditRequestResult | None:
    """[Buyer] Close a sent request as credited (needs a linked credit note; partly_credited when they
    cover less), declined (with the reason) or withdrawn. Closing one that stands for an amount held
    back releases what is still held: owed again on an unpaid invoice, or, for an invoice already paid
    without it, paid on the debit note named in debitNoteId or by the second payment recorded in
    payment.

    Args:
        credit_request_id (str):
        body (CloseCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CloseCreditRequestResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CloseCreditRequestInput,
) -> Response[ApiError | CloseCreditRequestResult]:
    """[Buyer] Close a sent request as credited (needs a linked credit note; partly_credited when they
    cover less), declined (with the reason) or withdrawn. Closing one that stands for an amount held
    back releases what is still held: owed again on an unpaid invoice, or, for an invoice already paid
    without it, paid on the debit note named in debitNoteId or by the second payment recorded in
    payment.

    Args:
        credit_request_id (str):
        body (CloseCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CloseCreditRequestResult]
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
    client: AuthenticatedClient | Client,
    body: CloseCreditRequestInput,
) -> ApiError | CloseCreditRequestResult | None:
    """[Buyer] Close a sent request as credited (needs a linked credit note; partly_credited when they
    cover less), declined (with the reason) or withdrawn. Closing one that stands for an amount held
    back releases what is still held: owed again on an unpaid invoice, or, for an invoice already paid
    without it, paid on the debit note named in debitNoteId or by the second payment recorded in
    payment.

    Args:
        credit_request_id (str):
        body (CloseCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CloseCreditRequestResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
            body=body,
        )
    ).parsed
