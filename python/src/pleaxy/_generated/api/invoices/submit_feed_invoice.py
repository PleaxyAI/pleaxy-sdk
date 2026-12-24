from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_feed_invoice_input import CreateFeedInvoiceInput
from ...models.invoice_supplier_view import InvoiceSupplierView
from ...models.supplier_credit_note_view import SupplierCreditNoteView
from ...types import Response


def _get_kwargs(
    connection_id: str,
    *,
    body: CreateFeedInvoiceInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/connections/{connection_id}".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | InvoiceSupplierView | SupplierCreditNoteView:
    if response.status_code == 201:

        def _parse_response_201(
            data: object,
        ) -> InvoiceSupplierView | SupplierCreditNoteView:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_submit_feed_invoice_result_type_0 = (
                    InvoiceSupplierView.from_dict(data)
                )

                return componentsschemas_submit_feed_invoice_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_submit_feed_invoice_result_type_1 = (
                SupplierCreditNoteView.from_dict(data)
            )

            return componentsschemas_submit_feed_invoice_result_type_1

        response_201 = _parse_response_201(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | InvoiceSupplierView | SupplierCreditNoteView]:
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
) -> Response[ApiError | InvoiceSupplierView | SupplierCreditNoteView]:
    r"""[Supplier] Submit an invoice - or a credit note: UBL <CreditNote>, a cXML credit memo, or JSON with
    documentType \"credit_note\" - to one connected buyer from an automated feed (JSON, UBL 2.1 or
    cXML). API key with the invoices:feed scope only; the buyer must turn on automated invoices for the
    connection.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceSupplierView | SupplierCreditNoteView]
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
) -> ApiError | InvoiceSupplierView | SupplierCreditNoteView | None:
    r"""[Supplier] Submit an invoice - or a credit note: UBL <CreditNote>, a cXML credit memo, or JSON with
    documentType \"credit_note\" - to one connected buyer from an automated feed (JSON, UBL 2.1 or
    cXML). API key with the invoices:feed scope only; the buyer must turn on automated invoices for the
    connection.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceSupplierView | SupplierCreditNoteView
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
) -> Response[ApiError | InvoiceSupplierView | SupplierCreditNoteView]:
    r"""[Supplier] Submit an invoice - or a credit note: UBL <CreditNote>, a cXML credit memo, or JSON with
    documentType \"credit_note\" - to one connected buyer from an automated feed (JSON, UBL 2.1 or
    cXML). API key with the invoices:feed scope only; the buyer must turn on automated invoices for the
    connection.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceSupplierView | SupplierCreditNoteView]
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
) -> ApiError | InvoiceSupplierView | SupplierCreditNoteView | None:
    r"""[Supplier] Submit an invoice - or a credit note: UBL <CreditNote>, a cXML credit memo, or JSON with
    documentType \"credit_note\" - to one connected buyer from an automated feed (JSON, UBL 2.1 or
    cXML). API key with the invoices:feed scope only; the buyer must turn on automated invoices for the
    connection.

    Args:
        connection_id (str):
        body (CreateFeedInvoiceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceSupplierView | SupplierCreditNoteView
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            body=body,
        )
    ).parsed
