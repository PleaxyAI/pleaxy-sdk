from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.list_invoice_counterparties_result import ListInvoiceCounterpartiesResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    per_connection: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["perConnection"] = per_connection

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/invoices/counterparties",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ListInvoiceCounterpartiesResult:
    if response.status_code == 200:
        response_200 = ListInvoiceCounterpartiesResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ListInvoiceCounterpartiesResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    per_connection: str | Unset = UNSET,
) -> Response[ApiError | ListInvoiceCounterpartiesResult]:
    """[Both] Active counterparties the caller can invoice through POST .../invoices with a connectionId -
    connection id, display name, the buyer's currency, and the open POs between exactly that pair; a
    Supplier caller also gets the buyer's regionName. One row per counterparty; a Buyer caller can pass
    ?perConnection=true to list every approved connection instead, each with approvedAt, feedReadiness
    and the feed's figures (feedAcceptedCount, feedLastAcceptedAt, feedValidCount, feedLastValidAt) and,
    when a supplier has several, multipleConnections. Without ?perConnection a Buyer caller also gets
    its off-platform suppliers: any supplier in its list with no Pleaxy account yet, invited or not
    (offPlatform: true, cloudProvider for a cloud provider; its open POs are the provider's own, or for
    any other supplier the ones that name its entry). For those, currency is only the default: the
    invoice takes its own currency. Human session only.

    Args:
        per_connection (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListInvoiceCounterpartiesResult]
    """

    kwargs = _get_kwargs(
        per_connection=per_connection,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    per_connection: str | Unset = UNSET,
) -> ApiError | ListInvoiceCounterpartiesResult | None:
    """[Both] Active counterparties the caller can invoice through POST .../invoices with a connectionId -
    connection id, display name, the buyer's currency, and the open POs between exactly that pair; a
    Supplier caller also gets the buyer's regionName. One row per counterparty; a Buyer caller can pass
    ?perConnection=true to list every approved connection instead, each with approvedAt, feedReadiness
    and the feed's figures (feedAcceptedCount, feedLastAcceptedAt, feedValidCount, feedLastValidAt) and,
    when a supplier has several, multipleConnections. Without ?perConnection a Buyer caller also gets
    its off-platform suppliers: any supplier in its list with no Pleaxy account yet, invited or not
    (offPlatform: true, cloudProvider for a cloud provider; its open POs are the provider's own, or for
    any other supplier the ones that name its entry). For those, currency is only the default: the
    invoice takes its own currency. Human session only.

    Args:
        per_connection (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListInvoiceCounterpartiesResult
    """

    return sync_detailed(
        client=client,
        per_connection=per_connection,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    per_connection: str | Unset = UNSET,
) -> Response[ApiError | ListInvoiceCounterpartiesResult]:
    """[Both] Active counterparties the caller can invoice through POST .../invoices with a connectionId -
    connection id, display name, the buyer's currency, and the open POs between exactly that pair; a
    Supplier caller also gets the buyer's regionName. One row per counterparty; a Buyer caller can pass
    ?perConnection=true to list every approved connection instead, each with approvedAt, feedReadiness
    and the feed's figures (feedAcceptedCount, feedLastAcceptedAt, feedValidCount, feedLastValidAt) and,
    when a supplier has several, multipleConnections. Without ?perConnection a Buyer caller also gets
    its off-platform suppliers: any supplier in its list with no Pleaxy account yet, invited or not
    (offPlatform: true, cloudProvider for a cloud provider; its open POs are the provider's own, or for
    any other supplier the ones that name its entry). For those, currency is only the default: the
    invoice takes its own currency. Human session only.

    Args:
        per_connection (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListInvoiceCounterpartiesResult]
    """

    kwargs = _get_kwargs(
        per_connection=per_connection,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    per_connection: str | Unset = UNSET,
) -> ApiError | ListInvoiceCounterpartiesResult | None:
    """[Both] Active counterparties the caller can invoice through POST .../invoices with a connectionId -
    connection id, display name, the buyer's currency, and the open POs between exactly that pair; a
    Supplier caller also gets the buyer's regionName. One row per counterparty; a Buyer caller can pass
    ?perConnection=true to list every approved connection instead, each with approvedAt, feedReadiness
    and the feed's figures (feedAcceptedCount, feedLastAcceptedAt, feedValidCount, feedLastValidAt) and,
    when a supplier has several, multipleConnections. Without ?perConnection a Buyer caller also gets
    its off-platform suppliers: any supplier in its list with no Pleaxy account yet, invited or not
    (offPlatform: true, cloudProvider for a cloud provider; its open POs are the provider's own, or for
    any other supplier the ones that name its entry). For those, currency is only the default: the
    invoice takes its own currency. Human session only.

    Args:
        per_connection (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListInvoiceCounterpartiesResult
    """

    return (
        await asyncio_detailed(
            client=client,
            per_connection=per_connection,
        )
    ).parsed
