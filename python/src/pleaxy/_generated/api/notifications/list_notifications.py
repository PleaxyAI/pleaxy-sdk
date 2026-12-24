from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.list_notifications_audience import (
    ListNotificationsAudience,
)
from ...models.notification import Notification
from ...types import UNSET, Response


def _get_kwargs(
    *,
    audience: ListNotificationsAudience,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_audience: str = audience
    params["audience"] = json_audience

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/notifications",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | list[Notification]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Notification.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | list[Notification]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    audience: ListNotificationsAudience,
) -> Response[ApiError | list[Notification]]:
    """[Both] List notifications (the 50 most recent)

    Args:
        audience (ListNotificationsAudience):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[Notification]]
    """

    kwargs = _get_kwargs(
        audience=audience,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    audience: ListNotificationsAudience,
) -> ApiError | list[Notification] | None:
    """[Both] List notifications (the 50 most recent)

    Args:
        audience (ListNotificationsAudience):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[Notification]
    """

    return sync_detailed(
        client=client,
        audience=audience,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    audience: ListNotificationsAudience,
) -> Response[ApiError | list[Notification]]:
    """[Both] List notifications (the 50 most recent)

    Args:
        audience (ListNotificationsAudience):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[Notification]]
    """

    kwargs = _get_kwargs(
        audience=audience,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    audience: ListNotificationsAudience,
) -> ApiError | list[Notification] | None:
    """[Both] List notifications (the 50 most recent)

    Args:
        audience (ListNotificationsAudience):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[Notification]
    """

    return (
        await asyncio_detailed(
            client=client,
            audience=audience,
        )
    ).parsed
