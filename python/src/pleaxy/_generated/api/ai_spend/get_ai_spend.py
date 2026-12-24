from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_spend_response import AiSpendResponse
from ...models.api_error import ApiError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period: str | Unset = UNSET,
    group_by: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["period"] = period

    params["groupBy"] = group_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ai-spend",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiSpendResponse | ApiError:
    if response.status_code == 200:
        response_200 = AiSpendResponse.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiSpendResponse | ApiError]:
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
    group_by: str | Unset = UNSET,
) -> Response[AiSpendResponse | ApiError]:
    """[Buyer] AI spend for a period (YYYY-MM, default this month), grouped by invoicer (default), vendor,
    model or costCenter: month to date, forecast, last month and the change, usage by meter, and beside
    each invoicer the open purchase order lines raised to it with what is left. Amounts stay in each
    invoicer's billing currency; totals are one entry per currency. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):
        group_by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSpendResponse | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
        group_by=group_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
    group_by: str | Unset = UNSET,
) -> AiSpendResponse | ApiError | None:
    """[Buyer] AI spend for a period (YYYY-MM, default this month), grouped by invoicer (default), vendor,
    model or costCenter: month to date, forecast, last month and the change, usage by meter, and beside
    each invoicer the open purchase order lines raised to it with what is left. Amounts stay in each
    invoicer's billing currency; totals are one entry per currency. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):
        group_by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSpendResponse | ApiError
    """

    return sync_detailed(
        client=client,
        period=period,
        group_by=group_by,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
    group_by: str | Unset = UNSET,
) -> Response[AiSpendResponse | ApiError]:
    """[Buyer] AI spend for a period (YYYY-MM, default this month), grouped by invoicer (default), vendor,
    model or costCenter: month to date, forecast, last month and the change, usage by meter, and beside
    each invoicer the open purchase order lines raised to it with what is left. Amounts stay in each
    invoicer's billing currency; totals are one entry per currency. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):
        group_by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSpendResponse | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
        group_by=group_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
    group_by: str | Unset = UNSET,
) -> AiSpendResponse | ApiError | None:
    """[Buyer] AI spend for a period (YYYY-MM, default this month), grouped by invoicer (default), vendor,
    model or costCenter: month to date, forecast, last month and the change, usage by meter, and beside
    each invoicer the open purchase order lines raised to it with what is left. Amounts stay in each
    invoicer's billing currency; totals are one entry per currency. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):
        group_by (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSpendResponse | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            period=period,
            group_by=group_by,
        )
    ).parsed
