from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.exchange_rates_view import ExchangeRatesView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    currency: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["currency"] = currency

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/exchange-rates",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ExchangeRatesView:
    if response.status_code == 200:
        response_200 = ExchangeRatesView.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ExchangeRatesView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    currency: str | Unset = UNSET,
) -> Response[ApiError | ExchangeRatesView]:
    """[Buyer] The currencies this workspace's orders, invoices and suppliers use, each with today's
    reference rate into your currency. `?currency=` adds one more currency's row. Used only for approval
    and spend checks; amounts are never converted. Signed-in session only: the rate provider's terms
    don't allow programmatic access to its rates. Rates by Exchange Rate API.

    Args:
        currency (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ExchangeRatesView]
    """

    kwargs = _get_kwargs(
        currency=currency,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    currency: str | Unset = UNSET,
) -> ApiError | ExchangeRatesView | None:
    """[Buyer] The currencies this workspace's orders, invoices and suppliers use, each with today's
    reference rate into your currency. `?currency=` adds one more currency's row. Used only for approval
    and spend checks; amounts are never converted. Signed-in session only: the rate provider's terms
    don't allow programmatic access to its rates. Rates by Exchange Rate API.

    Args:
        currency (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ExchangeRatesView
    """

    return sync_detailed(
        client=client,
        currency=currency,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    currency: str | Unset = UNSET,
) -> Response[ApiError | ExchangeRatesView]:
    """[Buyer] The currencies this workspace's orders, invoices and suppliers use, each with today's
    reference rate into your currency. `?currency=` adds one more currency's row. Used only for approval
    and spend checks; amounts are never converted. Signed-in session only: the rate provider's terms
    don't allow programmatic access to its rates. Rates by Exchange Rate API.

    Args:
        currency (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ExchangeRatesView]
    """

    kwargs = _get_kwargs(
        currency=currency,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    currency: str | Unset = UNSET,
) -> ApiError | ExchangeRatesView | None:
    """[Buyer] The currencies this workspace's orders, invoices and suppliers use, each with today's
    reference rate into your currency. `?currency=` adds one more currency's row. Used only for approval
    and spend checks; amounts are never converted. Signed-in session only: the rate provider's terms
    don't allow programmatic access to its rates. Rates by Exchange Rate API.

    Args:
        currency (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ExchangeRatesView
    """

    return (
        await asyncio_detailed(
            client=client,
            currency=currency,
        )
    ).parsed
