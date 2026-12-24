from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_renewal_rule import AiRenewalRule
from ...models.api_error import ApiError
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ai-spend/renewal-rule",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiRenewalRule | ApiError:
    if response.status_code == 200:
        response_200 = AiRenewalRule.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiRenewalRule | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AiRenewalRule | ApiError]:
    """[Buyer] The renewal automation rule: whether next month's AI orders are drafted from the forecast,
    from which day of the month, whether this month's uncovered spend is drafted too, and their last
    runs. 'view' on purchase orders.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiRenewalRule | ApiError]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> AiRenewalRule | ApiError | None:
    """[Buyer] The renewal automation rule: whether next month's AI orders are drafted from the forecast,
    from which day of the month, whether this month's uncovered spend is drafted too, and their last
    runs. 'view' on purchase orders.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiRenewalRule | ApiError
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AiRenewalRule | ApiError]:
    """[Buyer] The renewal automation rule: whether next month's AI orders are drafted from the forecast,
    from which day of the month, whether this month's uncovered spend is drafted too, and their last
    runs. 'view' on purchase orders.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiRenewalRule | ApiError]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> AiRenewalRule | ApiError | None:
    """[Buyer] The renewal automation rule: whether next month's AI orders are drafted from the forecast,
    from which day of the month, whether this month's uncovered spend is drafted too, and their last
    runs. 'view' on purchase orders.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiRenewalRule | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
