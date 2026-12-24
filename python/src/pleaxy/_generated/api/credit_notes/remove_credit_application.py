from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.invoice_buyer_view import InvoiceBuyerView
from ...models.invoice_supplier_view import InvoiceSupplierView
from ...types import Response


def _get_kwargs(
    invoice_id: str,
    application_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/invoices/{invoice_id}/credit-applications/{application_id}".format(
            invoice_id=quote(str(invoice_id), safe=""),
            application_id=quote(str(application_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | InvoiceBuyerView | InvoiceSupplierView:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> InvoiceBuyerView | InvoiceSupplierView:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_remove_credit_application_result_type_0 = (
                    InvoiceBuyerView.from_dict(data)
                )

                return componentsschemas_remove_credit_application_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_remove_credit_application_result_type_1 = (
                InvoiceSupplierView.from_dict(data)
            )

            return componentsschemas_remove_credit_application_result_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    application_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]:
    """[Buyer] Take a credit back off an invoice that isn't exported or paid. It goes back to its credit
    note.

    Args:
        invoice_id (str):
        application_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        application_id=application_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    application_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | InvoiceBuyerView | InvoiceSupplierView | None:
    """[Buyer] Take a credit back off an invoice that isn't exported or paid. It goes back to its credit
    note.

    Args:
        invoice_id (str):
        application_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView | InvoiceSupplierView
    """

    return sync_detailed(
        invoice_id=invoice_id,
        application_id=application_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    application_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]:
    """[Buyer] Take a credit back off an invoice that isn't exported or paid. It goes back to its credit
    note.

    Args:
        invoice_id (str):
        application_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        application_id=application_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    application_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | InvoiceBuyerView | InvoiceSupplierView | None:
    """[Buyer] Take a credit back off an invoice that isn't exported or paid. It goes back to its credit
    note.

    Args:
        invoice_id (str):
        application_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView | InvoiceSupplierView
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            application_id=application_id,
            client=client,
        )
    ).parsed
