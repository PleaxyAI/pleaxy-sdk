from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.budget_control_settings import BudgetControlSettings
from ...models.update_budget_control_input import UpdateBudgetControlInput
from ...types import Response


def _get_kwargs(
    *,
    body: UpdateBudgetControlInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/budget-control",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BudgetControlSettings:
    if response.status_code == 200:
        response_200 = BudgetControlSettings.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | BudgetControlSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBudgetControlInput,
) -> Response[ApiError | BudgetControlSettings]:
    """[Buyer] Change budget control. Applies to orders and requests submitted or approved from now on.
    Needs a signed-in session.

    Args:
        body (UpdateBudgetControlInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BudgetControlSettings]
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
    body: UpdateBudgetControlInput,
) -> ApiError | BudgetControlSettings | None:
    """[Buyer] Change budget control. Applies to orders and requests submitted or approved from now on.
    Needs a signed-in session.

    Args:
        body (UpdateBudgetControlInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BudgetControlSettings
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBudgetControlInput,
) -> Response[ApiError | BudgetControlSettings]:
    """[Buyer] Change budget control. Applies to orders and requests submitted or approved from now on.
    Needs a signed-in session.

    Args:
        body (UpdateBudgetControlInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BudgetControlSettings]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateBudgetControlInput,
) -> ApiError | BudgetControlSettings | None:
    """[Buyer] Change budget control. Applies to orders and requests submitted or approved from now on.
    Needs a signed-in session.

    Args:
        body (UpdateBudgetControlInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BudgetControlSettings
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
