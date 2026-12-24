from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.cloud_connection import CloudConnection
from ...models.cloud_connection_page import CloudConnectionPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud-connections",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CloudConnectionPage | list[CloudConnection]:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> CloudConnectionPage | list[CloudConnection]:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_list_cloud_connections_result_type_0 = (
                    CloudConnectionPage.from_dict(data)
                )

                return componentsschemas_list_cloud_connections_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            componentsschemas_list_cloud_connections_result_type_1 = []
            _componentsschemas_list_cloud_connections_result_type_1 = data
            for (
                componentsschemas_list_cloud_connections_result_type_1_item_data
            ) in _componentsschemas_list_cloud_connections_result_type_1:
                componentsschemas_list_cloud_connections_result_type_1_item = (
                    CloudConnection.from_dict(
                        componentsschemas_list_cloud_connections_result_type_1_item_data
                    )
                )

                componentsschemas_list_cloud_connections_result_type_1.append(
                    componentsschemas_list_cloud_connections_result_type_1_item
                )

            return componentsschemas_list_cloud_connections_result_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | CloudConnectionPage | list[CloudConnection]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | CloudConnectionPage | list[CloudConnection]]:
    """[Buyer] List cloud provider connections. With `limit` (1–200): one page, `{ items, nextCursor? }`,
    oldest first - pass `cursor` back for the next page. Without it: every connection, as before
    (unbounded; a workspace with thousands of bulk-connected accounts should page). 'view' on suppliers
    or on invoices.

    Args:
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CloudConnectionPage | list[CloudConnection]]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ApiError | CloudConnectionPage | list[CloudConnection] | None:
    """[Buyer] List cloud provider connections. With `limit` (1–200): one page, `{ items, nextCursor? }`,
    oldest first - pass `cursor` back for the next page. Without it: every connection, as before
    (unbounded; a workspace with thousands of bulk-connected accounts should page). 'view' on suppliers
    or on invoices.

    Args:
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CloudConnectionPage | list[CloudConnection]
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[ApiError | CloudConnectionPage | list[CloudConnection]]:
    """[Buyer] List cloud provider connections. With `limit` (1–200): one page, `{ items, nextCursor? }`,
    oldest first - pass `cursor` back for the next page. Without it: every connection, as before
    (unbounded; a workspace with thousands of bulk-connected accounts should page). 'view' on suppliers
    or on invoices.

    Args:
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CloudConnectionPage | list[CloudConnection]]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> ApiError | CloudConnectionPage | list[CloudConnection] | None:
    """[Buyer] List cloud provider connections. With `limit` (1–200): one page, `{ items, nextCursor? }`,
    oldest first - pass `cursor` back for the next page. Without it: every connection, as before
    (unbounded; a workspace with thousands of bulk-connected accounts should page). 'view' on suppliers
    or on invoices.

    Args:
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CloudConnectionPage | list[CloudConnection]
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
