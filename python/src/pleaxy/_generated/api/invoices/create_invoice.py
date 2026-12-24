from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_invoice_result_buyer_credit_note import (
    CreateInvoiceResultBuyerCreditNote,
)
from ...models.create_invoice_result_buyer_invoice import (
    CreateInvoiceResultBuyerInvoice,
)
from ...models.create_invoice_result_supplier_credit_note import (
    CreateInvoiceResultSupplierCreditNote,
)
from ...models.create_invoice_result_supplier_invoice import (
    CreateInvoiceResultSupplierInvoice,
)
from ...models.create_manual_invoice_input import CreateManualInvoiceInput
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateManualInvoiceInput,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ApiError
    | CreateInvoiceResultBuyerCreditNote
    | CreateInvoiceResultBuyerInvoice
    | CreateInvoiceResultSupplierCreditNote
    | CreateInvoiceResultSupplierInvoice
):
    if response.status_code == 201:

        def _parse_response_201(
            data: object,
        ) -> (
            CreateInvoiceResultBuyerCreditNote
            | CreateInvoiceResultBuyerInvoice
            | CreateInvoiceResultSupplierCreditNote
            | CreateInvoiceResultSupplierInvoice
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_create_invoice_result_type_0 = (
                    CreateInvoiceResultSupplierCreditNote.from_dict(data)
                )

                return componentsschemas_create_invoice_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_create_invoice_result_type_1 = (
                    CreateInvoiceResultBuyerCreditNote.from_dict(data)
                )

                return componentsschemas_create_invoice_result_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_create_invoice_result_type_2 = (
                    CreateInvoiceResultBuyerInvoice.from_dict(data)
                )

                return componentsschemas_create_invoice_result_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_create_invoice_result_type_3 = (
                CreateInvoiceResultSupplierInvoice.from_dict(data)
            )

            return componentsschemas_create_invoice_result_type_3

        response_201 = _parse_response_201(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ApiError
    | CreateInvoiceResultBuyerCreditNote
    | CreateInvoiceResultBuyerInvoice
    | CreateInvoiceResultSupplierCreditNote
    | CreateInvoiceResultSupplierInvoice
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateManualInvoiceInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[
    ApiError
    | CreateInvoiceResultBuyerCreditNote
    | CreateInvoiceResultBuyerInvoice
    | CreateInvoiceResultSupplierCreditNote
    | CreateInvoiceResultSupplierInvoice
]:
    r"""[Both] Record an invoice - or, with \"documentType\": \"credit_note\" and the body of
    CreateCreditNote, a credit note. JSON with connectionId: an invoice for one active counterparty (a
    buyer for one of its suppliers, including an off-platform cloud provider from GET
    .../invoices/counterparties; a supplier for one of its buyers, signed-in session only). The server
    computes the total from the line items, stores it in the buyer's workspace, and whoever entered it
    can't approve, resolve, export or record payment for it unless a signed-in person is the only one in
    the workspace who could; paying it through Stripe always takes someone else. cXML or UBL (buyer
    only): a supplier's document as received. JSON with supplier and amount and no connectionId (buyer
    only): deprecated, accepted until v2. A Supplier API key gets 400 SUPPLIER_DIRECT_INVOICE_RETIRED.

    Args:
        idempotency_key (str | Unset):
        body (CreateManualInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreateInvoiceResultBuyerCreditNote | CreateInvoiceResultBuyerInvoice | CreateInvoiceResultSupplierCreditNote | CreateInvoiceResultSupplierInvoice]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateManualInvoiceInput,
    idempotency_key: str | Unset = UNSET,
) -> (
    ApiError
    | CreateInvoiceResultBuyerCreditNote
    | CreateInvoiceResultBuyerInvoice
    | CreateInvoiceResultSupplierCreditNote
    | CreateInvoiceResultSupplierInvoice
    | None
):
    r"""[Both] Record an invoice - or, with \"documentType\": \"credit_note\" and the body of
    CreateCreditNote, a credit note. JSON with connectionId: an invoice for one active counterparty (a
    buyer for one of its suppliers, including an off-platform cloud provider from GET
    .../invoices/counterparties; a supplier for one of its buyers, signed-in session only). The server
    computes the total from the line items, stores it in the buyer's workspace, and whoever entered it
    can't approve, resolve, export or record payment for it unless a signed-in person is the only one in
    the workspace who could; paying it through Stripe always takes someone else. cXML or UBL (buyer
    only): a supplier's document as received. JSON with supplier and amount and no connectionId (buyer
    only): deprecated, accepted until v2. A Supplier API key gets 400 SUPPLIER_DIRECT_INVOICE_RETIRED.

    Args:
        idempotency_key (str | Unset):
        body (CreateManualInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreateInvoiceResultBuyerCreditNote | CreateInvoiceResultBuyerInvoice | CreateInvoiceResultSupplierCreditNote | CreateInvoiceResultSupplierInvoice
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateManualInvoiceInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[
    ApiError
    | CreateInvoiceResultBuyerCreditNote
    | CreateInvoiceResultBuyerInvoice
    | CreateInvoiceResultSupplierCreditNote
    | CreateInvoiceResultSupplierInvoice
]:
    r"""[Both] Record an invoice - or, with \"documentType\": \"credit_note\" and the body of
    CreateCreditNote, a credit note. JSON with connectionId: an invoice for one active counterparty (a
    buyer for one of its suppliers, including an off-platform cloud provider from GET
    .../invoices/counterparties; a supplier for one of its buyers, signed-in session only). The server
    computes the total from the line items, stores it in the buyer's workspace, and whoever entered it
    can't approve, resolve, export or record payment for it unless a signed-in person is the only one in
    the workspace who could; paying it through Stripe always takes someone else. cXML or UBL (buyer
    only): a supplier's document as received. JSON with supplier and amount and no connectionId (buyer
    only): deprecated, accepted until v2. A Supplier API key gets 400 SUPPLIER_DIRECT_INVOICE_RETIRED.

    Args:
        idempotency_key (str | Unset):
        body (CreateManualInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreateInvoiceResultBuyerCreditNote | CreateInvoiceResultBuyerInvoice | CreateInvoiceResultSupplierCreditNote | CreateInvoiceResultSupplierInvoice]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateManualInvoiceInput,
    idempotency_key: str | Unset = UNSET,
) -> (
    ApiError
    | CreateInvoiceResultBuyerCreditNote
    | CreateInvoiceResultBuyerInvoice
    | CreateInvoiceResultSupplierCreditNote
    | CreateInvoiceResultSupplierInvoice
    | None
):
    r"""[Both] Record an invoice - or, with \"documentType\": \"credit_note\" and the body of
    CreateCreditNote, a credit note. JSON with connectionId: an invoice for one active counterparty (a
    buyer for one of its suppliers, including an off-platform cloud provider from GET
    .../invoices/counterparties; a supplier for one of its buyers, signed-in session only). The server
    computes the total from the line items, stores it in the buyer's workspace, and whoever entered it
    can't approve, resolve, export or record payment for it unless a signed-in person is the only one in
    the workspace who could; paying it through Stripe always takes someone else. cXML or UBL (buyer
    only): a supplier's document as received. JSON with supplier and amount and no connectionId (buyer
    only): deprecated, accepted until v2. A Supplier API key gets 400 SUPPLIER_DIRECT_INVOICE_RETIRED.

    Args:
        idempotency_key (str | Unset):
        body (CreateManualInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreateInvoiceResultBuyerCreditNote | CreateInvoiceResultBuyerInvoice | CreateInvoiceResultSupplierCreditNote | CreateInvoiceResultSupplierInvoice
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
