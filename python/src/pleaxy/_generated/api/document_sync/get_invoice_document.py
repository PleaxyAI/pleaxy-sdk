from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.get_invoice_document_format import (
    GetInvoiceDocumentFormat,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invoice_id: str,
    *,
    format_: GetInvoiceDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_

    params["format"] = json_format_

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/invoices/{invoice_id}/document".format(
            invoice_id=quote(str(invoice_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError:
    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError]:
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
    format_: GetInvoiceDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> Response[ApiError]:
    """[Both] An invoice as a UBL 2.1 Invoice (?format=ubl, the default and only format), for the buyer's
    ERP to book or the supplier's archive: the lines, document-level discounts and charges, tax and
    withholdings, prepayments, the supplier's payment instructions, the PO and contract it bills. The
    supplier's view whoever asks: no matching, findings or approvals. Takes the same ?buyer= as
    GetInvoice.

    Args:
        invoice_id (str):
        format_ (GetInvoiceDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        format_=format_,
        buyer=buyer,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetInvoiceDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> ApiError | None:
    """[Both] An invoice as a UBL 2.1 Invoice (?format=ubl, the default and only format), for the buyer's
    ERP to book or the supplier's archive: the lines, document-level discounts and charges, tax and
    withholdings, prepayments, the supplier's payment instructions, the PO and contract it bills. The
    supplier's view whoever asks: no matching, findings or approvals. Takes the same ?buyer= as
    GetInvoice.

    Args:
        invoice_id (str):
        format_ (GetInvoiceDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
        format_=format_,
        buyer=buyer,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetInvoiceDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> Response[ApiError]:
    """[Both] An invoice as a UBL 2.1 Invoice (?format=ubl, the default and only format), for the buyer's
    ERP to book or the supplier's archive: the lines, document-level discounts and charges, tax and
    withholdings, prepayments, the supplier's payment instructions, the PO and contract it bills. The
    supplier's view whoever asks: no matching, findings or approvals. Takes the same ?buyer= as
    GetInvoice.

    Args:
        invoice_id (str):
        format_ (GetInvoiceDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        format_=format_,
        buyer=buyer,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    format_: GetInvoiceDocumentFormat | Unset = UNSET,
    buyer: str | Unset = UNSET,
) -> ApiError | None:
    """[Both] An invoice as a UBL 2.1 Invoice (?format=ubl, the default and only format), for the buyer's
    ERP to book or the supplier's archive: the lines, document-level discounts and charges, tax and
    withholdings, prepayments, the supplier's payment instructions, the PO and contract it bills. The
    supplier's view whoever asks: no matching, findings or approvals. Takes the same ?buyer= as
    GetInvoice.

    Args:
        invoice_id (str):
        format_ (GetInvoiceDocumentFormat | Unset):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
            format_=format_,
            buyer=buyer,
        )
    ).parsed
