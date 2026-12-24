from http import HTTPStatus
from io import BytesIO
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.payment_export_input import PaymentExportInput
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    *,
    body: PaymentExportInput | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/payment-export",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | File:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.text))

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PaymentExportInput | Unset = UNSET,
) -> Response[ApiError | File]:
    """[Buyer] Export approved, unpaid invoices as CSV for your own payment run, due date first, up to
    1,000. Send { invoiceIds: [...] } to export only those (a row's Export for payment); without it,
    every eligible invoice. A replaced invoice its credit notes don't cover in full is left out of a
    full export, and is 409 REPLACED_UNCREDITED when named until you send confirmReplaced: true (credit
    and rebill). Each exported invoice is locked until its payment is recorded or the export is
    withdrawn. Send paymentDate (YYYY-MM-DD, today or later: the day your run pays) to take early-
    payment discounts: an invoice whose deadline is on or after that date is exported at its amount due
    less the discount when takeEarlyPaymentDiscounts is true (default: the workspace's setting), and the
    file adds payment_date, early_payment_discount, early_payment_deadline and remittance_info (a line
    for the payment's reference); a run dated after the deadline pays the full amount. 400
    PAYMENT_RUN_DATE_INVALID for a date in the past or over a year ahead. Headers: X-Pleaxy-Export-Id,
    X-Pleaxy-Export-Count, X-Pleaxy-Export-Truncated, X-Pleaxy-Export-Discounted (how many take a
    discount). 422 NOTHING_TO_EXPORT when none are eligible. No bank details. Human session only.

    Args:
        body (PaymentExportInput | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | File]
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
    body: PaymentExportInput | Unset = UNSET,
) -> ApiError | File | None:
    """[Buyer] Export approved, unpaid invoices as CSV for your own payment run, due date first, up to
    1,000. Send { invoiceIds: [...] } to export only those (a row's Export for payment); without it,
    every eligible invoice. A replaced invoice its credit notes don't cover in full is left out of a
    full export, and is 409 REPLACED_UNCREDITED when named until you send confirmReplaced: true (credit
    and rebill). Each exported invoice is locked until its payment is recorded or the export is
    withdrawn. Send paymentDate (YYYY-MM-DD, today or later: the day your run pays) to take early-
    payment discounts: an invoice whose deadline is on or after that date is exported at its amount due
    less the discount when takeEarlyPaymentDiscounts is true (default: the workspace's setting), and the
    file adds payment_date, early_payment_discount, early_payment_deadline and remittance_info (a line
    for the payment's reference); a run dated after the deadline pays the full amount. 400
    PAYMENT_RUN_DATE_INVALID for a date in the past or over a year ahead. Headers: X-Pleaxy-Export-Id,
    X-Pleaxy-Export-Count, X-Pleaxy-Export-Truncated, X-Pleaxy-Export-Discounted (how many take a
    discount). 422 NOTHING_TO_EXPORT when none are eligible. No bank details. Human session only.

    Args:
        body (PaymentExportInput | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | File
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: PaymentExportInput | Unset = UNSET,
) -> Response[ApiError | File]:
    """[Buyer] Export approved, unpaid invoices as CSV for your own payment run, due date first, up to
    1,000. Send { invoiceIds: [...] } to export only those (a row's Export for payment); without it,
    every eligible invoice. A replaced invoice its credit notes don't cover in full is left out of a
    full export, and is 409 REPLACED_UNCREDITED when named until you send confirmReplaced: true (credit
    and rebill). Each exported invoice is locked until its payment is recorded or the export is
    withdrawn. Send paymentDate (YYYY-MM-DD, today or later: the day your run pays) to take early-
    payment discounts: an invoice whose deadline is on or after that date is exported at its amount due
    less the discount when takeEarlyPaymentDiscounts is true (default: the workspace's setting), and the
    file adds payment_date, early_payment_discount, early_payment_deadline and remittance_info (a line
    for the payment's reference); a run dated after the deadline pays the full amount. 400
    PAYMENT_RUN_DATE_INVALID for a date in the past or over a year ahead. Headers: X-Pleaxy-Export-Id,
    X-Pleaxy-Export-Count, X-Pleaxy-Export-Truncated, X-Pleaxy-Export-Discounted (how many take a
    discount). 422 NOTHING_TO_EXPORT when none are eligible. No bank details. Human session only.

    Args:
        body (PaymentExportInput | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | File]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: PaymentExportInput | Unset = UNSET,
) -> ApiError | File | None:
    """[Buyer] Export approved, unpaid invoices as CSV for your own payment run, due date first, up to
    1,000. Send { invoiceIds: [...] } to export only those (a row's Export for payment); without it,
    every eligible invoice. A replaced invoice its credit notes don't cover in full is left out of a
    full export, and is 409 REPLACED_UNCREDITED when named until you send confirmReplaced: true (credit
    and rebill). Each exported invoice is locked until its payment is recorded or the export is
    withdrawn. Send paymentDate (YYYY-MM-DD, today or later: the day your run pays) to take early-
    payment discounts: an invoice whose deadline is on or after that date is exported at its amount due
    less the discount when takeEarlyPaymentDiscounts is true (default: the workspace's setting), and the
    file adds payment_date, early_payment_discount, early_payment_deadline and remittance_info (a line
    for the payment's reference); a run dated after the deadline pays the full amount. 400
    PAYMENT_RUN_DATE_INVALID for a date in the past or over a year ahead. Headers: X-Pleaxy-Export-Id,
    X-Pleaxy-Export-Count, X-Pleaxy-Export-Truncated, X-Pleaxy-Export-Discounted (how many take a
    discount). 422 NOTHING_TO_EXPORT when none are eligible. No bank details. Human session only.

    Args:
        body (PaymentExportInput | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | File
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
