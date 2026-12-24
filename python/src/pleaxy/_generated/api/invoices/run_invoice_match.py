from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.invoice_buyer_view import InvoiceBuyerView
from ...types import Response


def _get_kwargs(
    invoice_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/{invoice_id}/run-match".format(
            invoice_id=quote(str(invoice_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | InvoiceBuyerView:
    if response.status_code == 201:
        response_201 = InvoiceBuyerView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | InvoiceBuyerView]:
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
) -> Response[ApiError | InvoiceBuyerView]:
    """[Buyer] Match an invoice: against the provider's usage for a cloud provider's order (Pleaxy runs
    that match itself as the invoice arrives; call this when it couldn't, e.g. no figure was in yet);
    otherwise against its PO and contract (2-way) and, on a 3-way order, what was received. On an
    invoice held as a discrepancy against its PO or contract (discrepancyReason: controls), checks it
    again against the PO and contract as they stand now: still over, its controlFindings are brought up
    to date; within them, it goes back to the match it would have been created with. Only against an
    approved PO.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | InvoiceBuyerView | None:
    """[Buyer] Match an invoice: against the provider's usage for a cloud provider's order (Pleaxy runs
    that match itself as the invoice arrives; call this when it couldn't, e.g. no figure was in yet);
    otherwise against its PO and contract (2-way) and, on a 3-way order, what was received. On an
    invoice held as a discrepancy against its PO or contract (discrepancyReason: controls), checks it
    again against the PO and contract as they stand now: still over, its controlFindings are brought up
    to date; within them, it goes back to the match it would have been created with. Only against an
    approved PO.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | InvoiceBuyerView]:
    """[Buyer] Match an invoice: against the provider's usage for a cloud provider's order (Pleaxy runs
    that match itself as the invoice arrives; call this when it couldn't, e.g. no figure was in yet);
    otherwise against its PO and contract (2-way) and, on a 3-way order, what was received. On an
    invoice held as a discrepancy against its PO or contract (discrepancyReason: controls), checks it
    again against the PO and contract as they stand now: still over, its controlFindings are brought up
    to date; within them, it goes back to the match it would have been created with. Only against an
    approved PO.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | InvoiceBuyerView | None:
    """[Buyer] Match an invoice: against the provider's usage for a cloud provider's order (Pleaxy runs
    that match itself as the invoice arrives; call this when it couldn't, e.g. no figure was in yet);
    otherwise against its PO and contract (2-way) and, on a 3-way order, what was received. On an
    invoice held as a discrepancy against its PO or contract (discrepancyReason: controls), checks it
    again against the PO and contract as they stand now: still over, its controlFindings are brought up
    to date; within them, it goes back to the match it would have been created with. Only against an
    approved PO.

    Args:
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
        )
    ).parsed
