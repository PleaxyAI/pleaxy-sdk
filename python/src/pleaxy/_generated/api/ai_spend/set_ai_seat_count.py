from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_seat_count import AiSeatCount
from ...models.api_error import ApiError
from ...models.set_ai_seat_count_input import SetAiSeatCountInput
from ...types import Response


def _get_kwargs(
    *,
    body: SetAiSeatCountInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/ai-spend/seats",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiSeatCount | ApiError:
    if response.status_code == 200:
        response_200 = AiSeatCount.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiSeatCount | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiSeatCountInput,
) -> Response[AiSeatCount | ApiError]:
    """[Buyer] Records a seat product's active users for a month, as the identity provider (Okta, Entra,
    Google Workspace, ...) or the provider's admin console reports them - from a person, a script or an
    agent - replacing that month's count. A connected GitHub, Cursor, Slack or Zoom account records its
    own count from the admin console each month (source provider_console), but never over one recorded
    here. Okta, connected under seat usage, is read per linked SaaS app and doesn't write these counts.
    An invoice billing more seats than that is a finding. 'edit' on invoices.

    Args:
        body (SetAiSeatCountInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSeatCount | ApiError]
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
    body: SetAiSeatCountInput,
) -> AiSeatCount | ApiError | None:
    """[Buyer] Records a seat product's active users for a month, as the identity provider (Okta, Entra,
    Google Workspace, ...) or the provider's admin console reports them - from a person, a script or an
    agent - replacing that month's count. A connected GitHub, Cursor, Slack or Zoom account records its
    own count from the admin console each month (source provider_console), but never over one recorded
    here. Okta, connected under seat usage, is read per linked SaaS app and doesn't write these counts.
    An invoice billing more seats than that is a finding. 'edit' on invoices.

    Args:
        body (SetAiSeatCountInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSeatCount | ApiError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiSeatCountInput,
) -> Response[AiSeatCount | ApiError]:
    """[Buyer] Records a seat product's active users for a month, as the identity provider (Okta, Entra,
    Google Workspace, ...) or the provider's admin console reports them - from a person, a script or an
    agent - replacing that month's count. A connected GitHub, Cursor, Slack or Zoom account records its
    own count from the admin console each month (source provider_console), but never over one recorded
    here. Okta, connected under seat usage, is read per linked SaaS app and doesn't write these counts.
    An invoice billing more seats than that is a finding. 'edit' on invoices.

    Args:
        body (SetAiSeatCountInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSeatCount | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiSeatCountInput,
) -> AiSeatCount | ApiError | None:
    """[Buyer] Records a seat product's active users for a month, as the identity provider (Okta, Entra,
    Google Workspace, ...) or the provider's admin console reports them - from a person, a script or an
    agent - replacing that month's count. A connected GitHub, Cursor, Slack or Zoom account records its
    own count from the admin console each month (source provider_console), but never over one recorded
    here. Okta, connected under seat usage, is read per linked SaaS app and doesn't write these counts.
    An invoice billing more seats than that is a finding. 'edit' on invoices.

    Args:
        body (SetAiSeatCountInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSeatCount | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
