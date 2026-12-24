from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_feed_invoice_input import CreateFeedInvoiceInput
from ...models.feed_validation_result import FeedValidationResult
from ...models.validate_feed_invoice_result_credit_note import (
    ValidateFeedInvoiceResultCreditNote,
)
from ...types import Response


def _get_kwargs(
    connection_id: str,
    *,
    body: CreateFeedInvoiceInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/connections/{connection_id}/validate".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> FeedValidationResult | ValidateFeedInvoiceResultCreditNote:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_validate_feed_invoice_result_type_0 = (
                    ValidateFeedInvoiceResultCreditNote.from_dict(data)
                )

                return componentsschemas_validate_feed_invoice_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_validate_feed_invoice_result_type_1 = (
                FeedValidationResult.from_dict(data)
            )

            return componentsschemas_validate_feed_invoice_result_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedInvoiceInput,
) -> Response[ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote]:
    """[Supplier] Check an invoice document against one connected buyer exactly as SubmitFeedInvoice would,
    writing nothing: no invoice, no number reservation, no notification. Same key, scope, formats and
    refusals; the buyer's switch is reported (feedEnabled) instead of enforced; 200 test calls per
    connection per day. findings and matchStatusOnSubmit cover only what both sides share (the PO, what
    was received against it, the contract and public price lists), with receipts compared exactly (no
    buyer tolerance or small-invoice exemption); findings from the buyer's own connections stay the
    buyer's.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedInvoiceInput,
) -> ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote | None:
    """[Supplier] Check an invoice document against one connected buyer exactly as SubmitFeedInvoice would,
    writing nothing: no invoice, no number reservation, no notification. Same key, scope, formats and
    refusals; the buyer's switch is reported (feedEnabled) instead of enforced; 200 test calls per
    connection per day. findings and matchStatusOnSubmit cover only what both sides share (the PO, what
    was received against it, the contract and public price lists), with receipts compared exactly (no
    buyer tolerance or small-invoice exemption); findings from the buyer's own connections stay the
    buyer's.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedInvoiceInput,
) -> Response[ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote]:
    """[Supplier] Check an invoice document against one connected buyer exactly as SubmitFeedInvoice would,
    writing nothing: no invoice, no number reservation, no notification. Same key, scope, formats and
    refusals; the buyer's switch is reported (feedEnabled) instead of enforced; 200 test calls per
    connection per day. findings and matchStatusOnSubmit cover only what both sides share (the PO, what
    was received against it, the contract and public price lists), with receipts compared exactly (no
    buyer tolerance or small-invoice exemption); findings from the buyer's own connections stay the
    buyer's.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateFeedInvoiceInput,
) -> ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote | None:
    """[Supplier] Check an invoice document against one connected buyer exactly as SubmitFeedInvoice would,
    writing nothing: no invoice, no number reservation, no notification. Same key, scope, formats and
    refusals; the buyer's switch is reported (feedEnabled) instead of enforced; 200 test calls per
    connection per day. findings and matchStatusOnSubmit cover only what both sides share (the PO, what
    was received against it, the contract and public price lists), with receipts compared exactly (no
    buyer tolerance or small-invoice exemption); findings from the buyer's own connections stay the
    buyer's.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FeedValidationResult | ValidateFeedInvoiceResultCreditNote
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            body=body,
        )
    ).parsed
