from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.apply_credits_input import ApplyCreditsInput
from ...models.invoice_buyer_view import InvoiceBuyerView
from ...models.invoice_supplier_view import InvoiceSupplierView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invoice_id: str,
    *,
    body: ApplyCreditsInput,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/{invoice_id}/credit-applications".format(
            invoice_id=quote(str(invoice_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | InvoiceBuyerView | InvoiceSupplierView:
    if response.status_code == 201:

        def _parse_response_201(data: object) -> InvoiceBuyerView | InvoiceSupplierView:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_apply_credits_result_type_0 = (
                    InvoiceBuyerView.from_dict(data)
                )

                return componentsschemas_apply_credits_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_apply_credits_result_type_1 = (
                InvoiceSupplierView.from_dict(data)
            )

            return componentsschemas_apply_credits_result_type_1

        response_201 = _parse_response_201(response.json())

        return response_201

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
    *,
    client: AuthenticatedClient | Client,
    body: ApplyCreditsInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]:
    """[Buyer] Apply accepted credit notes to an invoice, all or none, up to what it owes; an approved
    invoice covered in full is marked paid by credit. 409 when credits are settled in your accounting
    system.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (ApplyCreditsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyCreditsInput,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | InvoiceBuyerView | InvoiceSupplierView | None:
    """[Buyer] Apply accepted credit notes to an invoice, all or none, up to what it owes; an approved
    invoice covered in full is marked paid by credit. 409 when credits are settled in your accounting
    system.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (ApplyCreditsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView | InvoiceSupplierView
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyCreditsInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]:
    """[Buyer] Apply accepted credit notes to an invoice, all or none, up to what it owes; an approved
    invoice covered in full is marked paid by credit. 409 when credits are settled in your accounting
    system.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (ApplyCreditsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView | InvoiceSupplierView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ApplyCreditsInput,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | InvoiceBuyerView | InvoiceSupplierView | None:
    """[Buyer] Apply accepted credit notes to an invoice, all or none, up to what it owes; an approved
    invoice covered in full is marked paid by credit. 409 when credits are settled in your accounting
    system.

    Args:
        invoice_id (str):
        idempotency_key (str | Unset):
        body (ApplyCreditsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView | InvoiceSupplierView
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
