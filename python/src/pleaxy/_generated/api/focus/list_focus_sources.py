from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.list_focus_sources_result import ListFocusSourcesResult
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/focus-sources",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ListFocusSourcesResult:
    if response.status_code == 200:
        response_200 = ListFocusSourcesResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ListFocusSourcesResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ListFocusSourcesResult]:
    """[Buyer] Whether FOCUS import is on, and the workspace's FOCUS sources - uploads, an AWS Data Exports
    FOCUS export, an Azure Cost Management FOCUS export, Google Cloud's FOCUS table, Oracle Cloud's
    FOCUS reports or an S3-compatible bucket - each with its last run (months read, rows, skipped rows
    by reason, or why it failed), the months stored and the most common tag keys. 'view' on invoices.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListFocusSourcesResult]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ListFocusSourcesResult | None:
    """[Buyer] Whether FOCUS import is on, and the workspace's FOCUS sources - uploads, an AWS Data Exports
    FOCUS export, an Azure Cost Management FOCUS export, Google Cloud's FOCUS table, Oracle Cloud's
    FOCUS reports or an S3-compatible bucket - each with its last run (months read, rows, skipped rows
    by reason, or why it failed), the months stored and the most common tag keys. 'view' on invoices.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListFocusSourcesResult
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ListFocusSourcesResult]:
    """[Buyer] Whether FOCUS import is on, and the workspace's FOCUS sources - uploads, an AWS Data Exports
    FOCUS export, an Azure Cost Management FOCUS export, Google Cloud's FOCUS table, Oracle Cloud's
    FOCUS reports or an S3-compatible bucket - each with its last run (months read, rows, skipped rows
    by reason, or why it failed), the months stored and the most common tag keys. 'view' on invoices.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListFocusSourcesResult]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ListFocusSourcesResult | None:
    """[Buyer] Whether FOCUS import is on, and the workspace's FOCUS sources - uploads, an AWS Data Exports
    FOCUS export, an Azure Cost Management FOCUS export, Google Cloud's FOCUS table, Oracle Cloud's
    FOCUS reports or an S3-compatible bucket - each with its last run (months read, rows, skipped rows
    by reason, or why it failed), the months stored and the most common tag keys. 'view' on invoices.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListFocusSourcesResult
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
