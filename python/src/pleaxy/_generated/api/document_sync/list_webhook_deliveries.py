from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.list_webhook_deliveries_result import ListWebhookDeliveriesResult
from ...types import Response


def _get_kwargs(
    webhook_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/webhooks/{webhook_id}/deliveries".format(
            webhook_id=quote(str(webhook_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ListWebhookDeliveriesResult:
    if response.status_code == 200:
        response_200 = ListWebhookDeliveriesResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ListWebhookDeliveriesResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ListWebhookDeliveriesResult]:
    """[Both, admin] An endpoint's last 50 deliveries, newest first: { deliveries: [{ eventId, type,
    status: pending|delivered|failed, attempts, createdAt, nextAttemptAt, lastAttemptAt, lastStatus,
    lastErrorCode, deliveredAt }] }. Kept 30 days.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListWebhookDeliveriesResult]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ListWebhookDeliveriesResult | None:
    """[Both, admin] An endpoint's last 50 deliveries, newest first: { deliveries: [{ eventId, type,
    status: pending|delivered|failed, attempts, createdAt, nextAttemptAt, lastAttemptAt, lastStatus,
    lastErrorCode, deliveredAt }] }. Kept 30 days.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListWebhookDeliveriesResult
    """

    return sync_detailed(
        webhook_id=webhook_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ListWebhookDeliveriesResult]:
    """[Both, admin] An endpoint's last 50 deliveries, newest first: { deliveries: [{ eventId, type,
    status: pending|delivered|failed, attempts, createdAt, nextAttemptAt, lastAttemptAt, lastStatus,
    lastErrorCode, deliveredAt }] }. Kept 30 days.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ListWebhookDeliveriesResult]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ListWebhookDeliveriesResult | None:
    """[Both, admin] An endpoint's last 50 deliveries, newest first: { deliveries: [{ eventId, type,
    status: pending|delivered|failed, attempts, createdAt, nextAttemptAt, lastAttemptAt, lastStatus,
    lastErrorCode, deliveredAt }] }. Kept 30 days.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ListWebhookDeliveriesResult
    """

    return (
        await asyncio_detailed(
            webhook_id=webhook_id,
            client=client,
        )
    ).parsed
