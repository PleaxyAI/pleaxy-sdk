from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.get_budget_status_result import GetBudgetStatusResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    cost_center: str | Unset = UNSET,
    date: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["costCenter"] = cost_center

    params["date"] = date

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/budget-control/status",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | GetBudgetStatusResult:
    if response.status_code == 200:
        response_200 = GetBudgetStatusResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | GetBudgetStatusResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    cost_center: str | Unset = UNSET,
    date: str | Unset = UNSET,
) -> Response[ApiError | GetBudgetStatusResult]:
    """[Buyer] Budget, committed (approved orders not yet invoiced), actual (approved invoices) and
    remaining per cost center for the current period

    Args:
        cost_center (str | Unset):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetBudgetStatusResult]
    """

    kwargs = _get_kwargs(
        cost_center=cost_center,
        date=date,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    cost_center: str | Unset = UNSET,
    date: str | Unset = UNSET,
) -> ApiError | GetBudgetStatusResult | None:
    """[Buyer] Budget, committed (approved orders not yet invoiced), actual (approved invoices) and
    remaining per cost center for the current period

    Args:
        cost_center (str | Unset):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetBudgetStatusResult
    """

    return sync_detailed(
        client=client,
        cost_center=cost_center,
        date=date,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    cost_center: str | Unset = UNSET,
    date: str | Unset = UNSET,
) -> Response[ApiError | GetBudgetStatusResult]:
    """[Buyer] Budget, committed (approved orders not yet invoiced), actual (approved invoices) and
    remaining per cost center for the current period

    Args:
        cost_center (str | Unset):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetBudgetStatusResult]
    """

    kwargs = _get_kwargs(
        cost_center=cost_center,
        date=date,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    cost_center: str | Unset = UNSET,
    date: str | Unset = UNSET,
) -> ApiError | GetBudgetStatusResult | None:
    """[Buyer] Budget, committed (approved orders not yet invoiced), actual (approved invoices) and
    remaining per cost center for the current period

    Args:
        cost_center (str | Unset):
        date (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetBudgetStatusResult
    """

    return (
        await asyncio_detailed(
            client=client,
            cost_center=cost_center,
            date=date,
        )
    ).parsed
