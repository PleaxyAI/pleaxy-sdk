from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.feed_attempts_page import FeedAttemptsPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    connection_id: str,
    *,
    before: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["before"] = before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/supplier-connections/{connection_id}/feed-attempts".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | FeedAttemptsPage:
    if response.status_code == 200:
        response_200 = FeedAttemptsPage.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | FeedAttemptsPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    before: str | Unset = UNSET,
) -> Response[ApiError | FeedAttemptsPage]:
    """[Both] The feed attempt log for one of your connections: every call to its automated-invoice route
    or its validate twin that reached the connection, newest first, 50 a page (`?before=` the last row's
    cursor for the next). Both sides see the same rows. 404 when the connection isn't yours

    Args:
        connection_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FeedAttemptsPage]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        before=before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    before: str | Unset = UNSET,
) -> ApiError | FeedAttemptsPage | None:
    """[Both] The feed attempt log for one of your connections: every call to its automated-invoice route
    or its validate twin that reached the connection, newest first, 50 a page (`?before=` the last row's
    cursor for the next). Both sides see the same rows. 404 when the connection isn't yours

    Args:
        connection_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FeedAttemptsPage
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        before=before,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    before: str | Unset = UNSET,
) -> Response[ApiError | FeedAttemptsPage]:
    """[Both] The feed attempt log for one of your connections: every call to its automated-invoice route
    or its validate twin that reached the connection, newest first, 50 a page (`?before=` the last row's
    cursor for the next). Both sides see the same rows. 404 when the connection isn't yours

    Args:
        connection_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FeedAttemptsPage]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    before: str | Unset = UNSET,
) -> ApiError | FeedAttemptsPage | None:
    """[Both] The feed attempt log for one of your connections: every call to its automated-invoice route
    or its validate twin that reached the connection, newest first, 50 a page (`?before=` the last row's
    cursor for the next). Both sides see the same rows. 404 when the connection isn't yours

    Args:
        connection_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FeedAttemptsPage
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            before=before,
        )
    ).parsed
