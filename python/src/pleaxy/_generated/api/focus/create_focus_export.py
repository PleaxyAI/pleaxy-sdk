from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_focus_export_input import CreateFocusExportInput
from ...models.focus_export import FocusExport
from ...types import Response


def _get_kwargs(
    *,
    body: CreateFocusExportInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/focus-exports",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | FocusExport:
    if response.status_code == 201:
        response_201 = FocusExport.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | FocusExport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFocusExportInput,
) -> Response[ApiError | FocusExport]:
    """[Buyer] Export the workspace's invoices, debit notes and accepted credit notes for billing periods
    from..to (YYYY-MM, at most 36 months) as a FOCUS Cost and Usage dataset in CSV (version 1.2 by
    default, or 1.4 or 1.5), with a metadata file. A 1.5 file states each AI line's model, token
    direction and cache action in SkuPriceDetails. One row per line, tax entry and adjustment; credit
    notes negative; amounts in each document's currency. include=non_cloud leaves out cloud and AI
    providers' invoices. Returns download links valid 15 minutes; the files are kept 7 days. 'view' on
    invoices.

    Args:
        body (CreateFocusExportInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FocusExport]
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
    body: CreateFocusExportInput,
) -> ApiError | FocusExport | None:
    """[Buyer] Export the workspace's invoices, debit notes and accepted credit notes for billing periods
    from..to (YYYY-MM, at most 36 months) as a FOCUS Cost and Usage dataset in CSV (version 1.2 by
    default, or 1.4 or 1.5), with a metadata file. A 1.5 file states each AI line's model, token
    direction and cache action in SkuPriceDetails. One row per line, tax entry and adjustment; credit
    notes negative; amounts in each document's currency. include=non_cloud leaves out cloud and AI
    providers' invoices. Returns download links valid 15 minutes; the files are kept 7 days. 'view' on
    invoices.

    Args:
        body (CreateFocusExportInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FocusExport
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFocusExportInput,
) -> Response[ApiError | FocusExport]:
    """[Buyer] Export the workspace's invoices, debit notes and accepted credit notes for billing periods
    from..to (YYYY-MM, at most 36 months) as a FOCUS Cost and Usage dataset in CSV (version 1.2 by
    default, or 1.4 or 1.5), with a metadata file. A 1.5 file states each AI line's model, token
    direction and cache action in SkuPriceDetails. One row per line, tax entry and adjustment; credit
    notes negative; amounts in each document's currency. include=non_cloud leaves out cloud and AI
    providers' invoices. Returns download links valid 15 minutes; the files are kept 7 days. 'view' on
    invoices.

    Args:
        body (CreateFocusExportInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FocusExport]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFocusExportInput,
) -> ApiError | FocusExport | None:
    """[Buyer] Export the workspace's invoices, debit notes and accepted credit notes for billing periods
    from..to (YYYY-MM, at most 36 months) as a FOCUS Cost and Usage dataset in CSV (version 1.2 by
    default, or 1.4 or 1.5), with a metadata file. A 1.5 file states each AI line's model, token
    direction and cache action in SkuPriceDetails. One row per line, tax entry and adjustment; credit
    notes negative; amounts in each document's currency. include=non_cloud leaves out cloud and AI
    providers' invoices. Returns download links valid 15 minutes; the files are kept 7 days. 'view' on
    invoices.

    Args:
        body (CreateFocusExportInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FocusExport
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
