from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.update_usage_alert_settings_input import UpdateUsageAlertSettingsInput
from ...models.usage_alert_settings import UsageAlertSettings
from ...types import Response


def _get_kwargs(
    *,
    body: UpdateUsageAlertSettingsInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/usage-alerts/settings",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | UsageAlertSettings:
    if response.status_code == 200:
        response_200 = UsageAlertSettings.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | UsageAlertSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUsageAlertSettingsInput,
) -> Response[ApiError | UsageAlertSettings]:
    """[Buyer] Turn usage anomaly alerts on or off, set their sensitivity (low, medium, high), or set the
    minimum a finding must reach in a currency. The workspace administrator only, signed in.

    Args:
        body (UpdateUsageAlertSettingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | UsageAlertSettings]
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
    body: UpdateUsageAlertSettingsInput,
) -> ApiError | UsageAlertSettings | None:
    """[Buyer] Turn usage anomaly alerts on or off, set their sensitivity (low, medium, high), or set the
    minimum a finding must reach in a currency. The workspace administrator only, signed in.

    Args:
        body (UpdateUsageAlertSettingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | UsageAlertSettings
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUsageAlertSettingsInput,
) -> Response[ApiError | UsageAlertSettings]:
    """[Buyer] Turn usage anomaly alerts on or off, set their sensitivity (low, medium, high), or set the
    minimum a finding must reach in a currency. The workspace administrator only, signed in.

    Args:
        body (UpdateUsageAlertSettingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | UsageAlertSettings]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUsageAlertSettingsInput,
) -> ApiError | UsageAlertSettings | None:
    """[Buyer] Turn usage anomaly alerts on or off, set their sensitivity (low, medium, high), or set the
    minimum a finding must reach in a currency. The workspace administrator only, signed in.

    Args:
        body (UpdateUsageAlertSettingsInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | UsageAlertSettings
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
