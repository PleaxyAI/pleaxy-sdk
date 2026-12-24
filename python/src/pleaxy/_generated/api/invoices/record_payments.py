from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.record_payments_batch_input import RecordPaymentsBatchInput
from ...models.record_payments_result import RecordPaymentsResult
from ...types import Response


def _get_kwargs(
    *,
    body: RecordPaymentsBatchInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/payment-records",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | RecordPaymentsResult:
    if response.status_code == 200:
        response_200 = RecordPaymentsResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | RecordPaymentsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RecordPaymentsBatchInput,
) -> Response[ApiError | RecordPaymentsResult]:
    """[Buyer] Record payments your ERP or bank feed already made outside Pleaxy - wires, checks, ACH, card
    - so each supplier gets its payment notice, remittance advice and sync event without anyone retyping
    it: { payments: [{ invoiceId, method, paymentDate, reference, note?, ...RecordPayment's currency and
    withholding fields }] }, 1-50 per call. Each payment follows RecordPayment's rules and is answered
    on its own: { results: [{ invoiceId, outcome: recorded|already_recorded|refused, status, code?,
    message?, messageId?, params? }], recorded, alreadyRecorded, refused }, always 200 once the body is
    valid. Repeating a payment is safe (already_recorded). An invoice approved by an API key is still
    refused. Up to 500 payments per key per UTC day; past that each payment is refused with 429
    RATE_LIMITED. Every call that records a payment raises a payments_recorded_by_key notification in
    the workspace naming the key and the invoices, so a payment nobody made is seen and withdrawn. API
    key with the payments:record scope only, minted with a procurementRole that can edit invoices.

    Args:
        body (RecordPaymentsBatchInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RecordPaymentsResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: RecordPaymentsBatchInput,
) -> ApiError | RecordPaymentsResult | None:
    """[Buyer] Record payments your ERP or bank feed already made outside Pleaxy - wires, checks, ACH, card
    - so each supplier gets its payment notice, remittance advice and sync event without anyone retyping
    it: { payments: [{ invoiceId, method, paymentDate, reference, note?, ...RecordPayment's currency and
    withholding fields }] }, 1-50 per call. Each payment follows RecordPayment's rules and is answered
    on its own: { results: [{ invoiceId, outcome: recorded|already_recorded|refused, status, code?,
    message?, messageId?, params? }], recorded, alreadyRecorded, refused }, always 200 once the body is
    valid. Repeating a payment is safe (already_recorded). An invoice approved by an API key is still
    refused. Up to 500 payments per key per UTC day; past that each payment is refused with 429
    RATE_LIMITED. Every call that records a payment raises a payments_recorded_by_key notification in
    the workspace naming the key and the invoices, so a payment nobody made is seen and withdrawn. API
    key with the payments:record scope only, minted with a procurementRole that can edit invoices.

    Args:
        body (RecordPaymentsBatchInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RecordPaymentsResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: RecordPaymentsBatchInput,
) -> Response[ApiError | RecordPaymentsResult]:
    """[Buyer] Record payments your ERP or bank feed already made outside Pleaxy - wires, checks, ACH, card
    - so each supplier gets its payment notice, remittance advice and sync event without anyone retyping
    it: { payments: [{ invoiceId, method, paymentDate, reference, note?, ...RecordPayment's currency and
    withholding fields }] }, 1-50 per call. Each payment follows RecordPayment's rules and is answered
    on its own: { results: [{ invoiceId, outcome: recorded|already_recorded|refused, status, code?,
    message?, messageId?, params? }], recorded, alreadyRecorded, refused }, always 200 once the body is
    valid. Repeating a payment is safe (already_recorded). An invoice approved by an API key is still
    refused. Up to 500 payments per key per UTC day; past that each payment is refused with 429
    RATE_LIMITED. Every call that records a payment raises a payments_recorded_by_key notification in
    the workspace naming the key and the invoices, so a payment nobody made is seen and withdrawn. API
    key with the payments:record scope only, minted with a procurementRole that can edit invoices.

    Args:
        body (RecordPaymentsBatchInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RecordPaymentsResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: RecordPaymentsBatchInput,
) -> ApiError | RecordPaymentsResult | None:
    """[Buyer] Record payments your ERP or bank feed already made outside Pleaxy - wires, checks, ACH, card
    - so each supplier gets its payment notice, remittance advice and sync event without anyone retyping
    it: { payments: [{ invoiceId, method, paymentDate, reference, note?, ...RecordPayment's currency and
    withholding fields }] }, 1-50 per call. Each payment follows RecordPayment's rules and is answered
    on its own: { results: [{ invoiceId, outcome: recorded|already_recorded|refused, status, code?,
    message?, messageId?, params? }], recorded, alreadyRecorded, refused }, always 200 once the body is
    valid. Repeating a payment is safe (already_recorded). An invoice approved by an API key is still
    refused. Up to 500 payments per key per UTC day; past that each payment is refused with 429
    RATE_LIMITED. Every call that records a payment raises a payments_recorded_by_key notification in
    the workspace naming the key and the invoices, so a payment nobody made is seen and withdrawn. API
    key with the payments:record scope only, minted with a procurementRole that can edit invoices.

    Args:
        body (RecordPaymentsBatchInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RecordPaymentsResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
