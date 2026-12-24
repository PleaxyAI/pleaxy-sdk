from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_cost_centers_response import AiCostCentersResponse
from ...models.api_error import ApiError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ai-spend/cost-centers",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiCostCentersResponse | ApiError:
    if response.status_code == 200:
        response_200 = AiCostCentersResponse.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiCostCentersResponse | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> Response[AiCostCentersResponse | ApiError]:
    """[Buyer] Each cost center's budget, committed and actual (budget control's figures) with the month's
    attributed AI usage as accruing and its forecast, in the budget's currency, the percent with the
    forecast, and the alert threshold sent; plus what is unattributed. 'view' on purchase orders.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiCostCentersResponse | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> AiCostCentersResponse | ApiError | None:
    """[Buyer] Each cost center's budget, committed and actual (budget control's figures) with the month's
    attributed AI usage as accruing and its forecast, in the budget's currency, the percent with the
    forecast, and the alert threshold sent; plus what is unattributed. 'view' on purchase orders.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiCostCentersResponse | ApiError
    """

    return sync_detailed(
        client=client,
        period=period,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> Response[AiCostCentersResponse | ApiError]:
    """[Buyer] Each cost center's budget, committed and actual (budget control's figures) with the month's
    attributed AI usage as accruing and its forecast, in the budget's currency, the percent with the
    forecast, and the alert threshold sent; plus what is unattributed. 'view' on purchase orders.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiCostCentersResponse | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> AiCostCentersResponse | ApiError | None:
    """[Buyer] Each cost center's budget, committed and actual (budget control's figures) with the month's
    attributed AI usage as accruing and its forecast, in the budget's currency, the percent with the
    forecast, and the alert threshold sent; plus what is unattributed. 'view' on purchase orders.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiCostCentersResponse | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            period=period,
        )
    ).parsed
