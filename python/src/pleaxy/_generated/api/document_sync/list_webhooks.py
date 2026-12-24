from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.list_webhooks_result import ListWebhooksResult
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ListWebhooksResult:
    if response.status_code == 200:
        response_200 = ListWebhooksResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ListWebhooksResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ListWebhooksResult]:
    """[Both, admin] Your side's webhook endpoints and the event types they can take: { endpoints: [{ id,
    url, description, events, enabled, secretHint, lastAttemptAt, lastStatus, lastErrorCode,
    lastSuccessAt, failedDeliveries }], eventTypes }. Never the signing secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListWebhooksResult]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ListWebhooksResult | None:
    """[Both, admin] Your side's webhook endpoints and the event types they can take: { endpoints: [{ id,
    url, description, events, enabled, secretHint, lastAttemptAt, lastStatus, lastErrorCode,
    lastSuccessAt, failedDeliveries }], eventTypes }. Never the signing secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListWebhooksResult
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ListWebhooksResult]:
    """[Both, admin] Your side's webhook endpoints and the event types they can take: { endpoints: [{ id,
    url, description, events, enabled, secretHint, lastAttemptAt, lastStatus, lastErrorCode,
    lastSuccessAt, failedDeliveries }], eventTypes }. Never the signing secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListWebhooksResult]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ListWebhooksResult | None:
    """[Both, admin] Your side's webhook endpoints and the event types they can take: { endpoints: [{ id,
    url, description, events, enabled, secretHint, lastAttemptAt, lastStatus, lastErrorCode,
    lastSuccessAt, failedDeliveries }], eventTypes }. Never the signing secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListWebhooksResult
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
