from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.set_exchange_rate_warning_result import SetExchangeRateWarningResult
from ...models.set_warning_pct_input import SetWarningPctInput
from ...types import Response


def _get_kwargs(
    *,
    body: SetWarningPctInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/exchange-rates",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SetExchangeRateWarningResult:
    if response.status_code == 200:
        response_200 = SetExchangeRateWarningResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SetExchangeRateWarningResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetWarningPctInput,
) -> Response[ApiError | SetExchangeRateWarningResult]:
    """[Buyer] Set how far (percent, 0–100) an invoice's stated rate may be from the reference rate before
    the invoice is flagged. Default 5. Administrators only, signed-in session only.

    Args:
        body (SetWarningPctInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SetExchangeRateWarningResult]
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
    body: SetWarningPctInput,
) -> ApiError | SetExchangeRateWarningResult | None:
    """[Buyer] Set how far (percent, 0–100) an invoice's stated rate may be from the reference rate before
    the invoice is flagged. Default 5. Administrators only, signed-in session only.

    Args:
        body (SetWarningPctInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SetExchangeRateWarningResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetWarningPctInput,
) -> Response[ApiError | SetExchangeRateWarningResult]:
    """[Buyer] Set how far (percent, 0–100) an invoice's stated rate may be from the reference rate before
    the invoice is flagged. Default 5. Administrators only, signed-in session only.

    Args:
        body (SetWarningPctInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SetExchangeRateWarningResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SetWarningPctInput,
) -> ApiError | SetExchangeRateWarningResult | None:
    """[Buyer] Set how far (percent, 0–100) an invoice's stated rate may be from the reference rate before
    the invoice is flagged. Default 5. Administrators only, signed-in session only.

    Args:
        body (SetWarningPctInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SetExchangeRateWarningResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
