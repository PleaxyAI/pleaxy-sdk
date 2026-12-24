from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.get_focus_source_period_result import GetFocusSourcePeriodResult
from ...types import Response


def _get_kwargs(
    source_id: str,
    period: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/focus-sources/{source_id}/periods/{period}".format(
            source_id=quote(str(source_id), safe=""),
            period=quote(str(period), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | GetFocusSourcePeriodResult:
    if response.status_code == 200:
        response_200 = GetFocusSourcePeriodResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | GetFocusSourcePeriodResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    source_id: str,
    period: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | GetFocusSourcePeriodResult]:
    """[Buyer] One stored month of a FOCUS source: totals by currency, each invoice by number (by category
    and service), spend by cost center (from the tag attribution rules) and by issuer. 'view' on
    invoices.

    Args:
        source_id (str):
        period (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetFocusSourcePeriodResult]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    source_id: str,
    period: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | GetFocusSourcePeriodResult | None:
    """[Buyer] One stored month of a FOCUS source: totals by currency, each invoice by number (by category
    and service), spend by cost center (from the tag attribution rules) and by issuer. 'view' on
    invoices.

    Args:
        source_id (str):
        period (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetFocusSourcePeriodResult
    """

    return sync_detailed(
        source_id=source_id,
        period=period,
        client=client,
    ).parsed


async def asyncio_detailed(
    source_id: str,
    period: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | GetFocusSourcePeriodResult]:
    """[Buyer] One stored month of a FOCUS source: totals by currency, each invoice by number (by category
    and service), spend by cost center (from the tag attribution rules) and by issuer. 'view' on
    invoices.

    Args:
        source_id (str):
        period (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetFocusSourcePeriodResult]
    """

    kwargs = _get_kwargs(
        source_id=source_id,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    source_id: str,
    period: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | GetFocusSourcePeriodResult | None:
    """[Buyer] One stored month of a FOCUS source: totals by currency, each invoice by number (by category
    and service), spend by cost center (from the tag attribution rules) and by issuer. 'view' on
    invoices.

    Args:
        source_id (str):
        period (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetFocusSourcePeriodResult
    """

    return (
        await asyncio_detailed(
            source_id=source_id,
            period=period,
            client=client,
        )
    ).parsed
