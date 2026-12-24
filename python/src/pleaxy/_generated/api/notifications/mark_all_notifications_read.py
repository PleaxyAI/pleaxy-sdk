from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.mark_all_notifications_read_audience import (
    MarkAllNotificationsReadAudience,
)
from ...models.mark_all_notifications_read_result import MarkAllNotificationsReadResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    audience: MarkAllNotificationsReadAudience,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_audience: str = audience
    params["audience"] = json_audience

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/notifications/read-all",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | MarkAllNotificationsReadResult:
    if response.status_code == 201:
        response_201 = MarkAllNotificationsReadResult.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | MarkAllNotificationsReadResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    audience: MarkAllNotificationsReadAudience,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | MarkAllNotificationsReadResult]:
    """[Both] Mark all notifications as read

    Args:
        audience (MarkAllNotificationsReadAudience):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | MarkAllNotificationsReadResult]
    """

    kwargs = _get_kwargs(
        audience=audience,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    audience: MarkAllNotificationsReadAudience,
    cursor: str | Unset = UNSET,
) -> ApiError | MarkAllNotificationsReadResult | None:
    """[Both] Mark all notifications as read

    Args:
        audience (MarkAllNotificationsReadAudience):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | MarkAllNotificationsReadResult
    """

    return sync_detailed(
        client=client,
        audience=audience,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    audience: MarkAllNotificationsReadAudience,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | MarkAllNotificationsReadResult]:
    """[Both] Mark all notifications as read

    Args:
        audience (MarkAllNotificationsReadAudience):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | MarkAllNotificationsReadResult]
    """

    kwargs = _get_kwargs(
        audience=audience,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    audience: MarkAllNotificationsReadAudience,
    cursor: str | Unset = UNSET,
) -> ApiError | MarkAllNotificationsReadResult | None:
    """[Both] Mark all notifications as read

    Args:
        audience (MarkAllNotificationsReadAudience):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | MarkAllNotificationsReadResult
    """

    return (
        await asyncio_detailed(
            client=client,
            audience=audience,
            cursor=cursor,
        )
    ).parsed
