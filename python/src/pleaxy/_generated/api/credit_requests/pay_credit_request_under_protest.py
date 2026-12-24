from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.pay_credit_request_under_protest_result import (
    PayCreditRequestUnderProtestResult,
)
from ...models.pay_under_protest_input import PayUnderProtestInput
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
    *,
    body: PayUnderProtestInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/credit-requests/{credit_request_id}/pay-under-protest".format(
            credit_request_id=quote(str(credit_request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PayCreditRequestUnderProtestResult:
    if response.status_code == 200:
        response_200 = PayCreditRequestUnderProtestResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | PayCreditRequestUnderProtestResult]:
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
    body: PayUnderProtestInput,
) -> Response[ApiError | PayCreditRequestUnderProtestResult]:
    """[Buyer] Pay what is still held back for a sent request after all, and keep the request open: the
    invoice is no longer short while you wait for the credit note. On an invoice nothing was paid on,
    the amount is owed again with the rest. On one already paid without it, send the second payment you
    made in payment. 409 while the invoice is in a payment export or a payment through Pleaxy is under
    way.

    Args:
        credit_request_id (str):
        body (PayUnderProtestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PayCreditRequestUnderProtestResult]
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
    body: PayUnderProtestInput,
) -> ApiError | PayCreditRequestUnderProtestResult | None:
    """[Buyer] Pay what is still held back for a sent request after all, and keep the request open: the
    invoice is no longer short while you wait for the credit note. On an invoice nothing was paid on,
    the amount is owed again with the rest. On one already paid without it, send the second payment you
    made in payment. 409 while the invoice is in a payment export or a payment through Pleaxy is under
    way.

    Args:
        credit_request_id (str):
        body (PayUnderProtestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PayCreditRequestUnderProtestResult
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
    body: PayUnderProtestInput,
) -> Response[ApiError | PayCreditRequestUnderProtestResult]:
    """[Buyer] Pay what is still held back for a sent request after all, and keep the request open: the
    invoice is no longer short while you wait for the credit note. On an invoice nothing was paid on,
    the amount is owed again with the rest. On one already paid without it, send the second payment you
    made in payment. 409 while the invoice is in a payment export or a payment through Pleaxy is under
    way.

    Args:
        credit_request_id (str):
        body (PayUnderProtestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PayCreditRequestUnderProtestResult]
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
    body: PayUnderProtestInput,
) -> ApiError | PayCreditRequestUnderProtestResult | None:
    """[Buyer] Pay what is still held back for a sent request after all, and keep the request open: the
    invoice is no longer short while you wait for the credit note. On an invoice nothing was paid on,
    the amount is owed again with the rest. On one already paid without it, send the second payment you
    made in payment. 409 while the invoice is in a payment export or a payment through Pleaxy is under
    way.

    Args:
        credit_request_id (str):
        body (PayUnderProtestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PayCreditRequestUnderProtestResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
            body=body,
        )
    ).parsed
