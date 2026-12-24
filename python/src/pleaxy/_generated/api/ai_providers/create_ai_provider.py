from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_provider import AiProvider
from ...models.api_error import ApiError
from ...models.create_ai_provider_input import CreateAiProviderInput
from ...types import Response


def _get_kwargs(
    *,
    body: CreateAiProviderInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ai-providers",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiProvider | ApiError:
    if response.status_code == 201:
        response_201 = AiProvider.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiProvider | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAiProviderInput,
) -> Response[AiProvider | ApiError]:
    """[Buyer] Connect a direct AI provider whose connector is switched on. OpenAI, Anthropic and Mistral
    take a read-only admin key, checked with one read before anything is saved and then stored KMS-
    encrypted; Snowflake gets a key pair Pleaxy generates, returned pending with its public key to
    assign to the service user (sync then finishes connecting). Seat tools read only the month's active
    users for the seat check: Cursor (an Admin API key), Slack (a workspace admin's xoxp- user token
    with the admin scope) and Zoom (a Server-to-Server OAuth app: `zoom.accountId` and `zoom.clientId`,
    the client secret as key). Usage-billed suppliers read only the month's billed total, for the
    invoice check: Datadog (`datadog.site` and `datadog.apiKey`, a service account's application key
    scoped to usage_read and billing_read as key), Twilio (`twilio.accountSid` and `twilio.keySid`, a
    restricted key's secret with Usage Records read as key), MongoDB Atlas (`mongodb.orgId` and
    `mongodb.clientId`, an Organization Billing Viewer service account's client secret as key),
    Confluent Cloud (`confluent.keyId`, a BillingAdmin service account's Cloud API key secret as key)
    and Vercel (`vercel.teamId`, a team-scoped token as key). Confluent and Vercel offer no read-only
    billing credential: theirs can also change billing settings, and Pleaxy only reads with it. Seats
    the provider's pre-created supplier row. Counts toward the plan's provider limit. 'create' on
    suppliers.

    Args:
        body (CreateAiProviderInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiProvider | ApiError]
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
    body: CreateAiProviderInput,
) -> AiProvider | ApiError | None:
    """[Buyer] Connect a direct AI provider whose connector is switched on. OpenAI, Anthropic and Mistral
    take a read-only admin key, checked with one read before anything is saved and then stored KMS-
    encrypted; Snowflake gets a key pair Pleaxy generates, returned pending with its public key to
    assign to the service user (sync then finishes connecting). Seat tools read only the month's active
    users for the seat check: Cursor (an Admin API key), Slack (a workspace admin's xoxp- user token
    with the admin scope) and Zoom (a Server-to-Server OAuth app: `zoom.accountId` and `zoom.clientId`,
    the client secret as key). Usage-billed suppliers read only the month's billed total, for the
    invoice check: Datadog (`datadog.site` and `datadog.apiKey`, a service account's application key
    scoped to usage_read and billing_read as key), Twilio (`twilio.accountSid` and `twilio.keySid`, a
    restricted key's secret with Usage Records read as key), MongoDB Atlas (`mongodb.orgId` and
    `mongodb.clientId`, an Organization Billing Viewer service account's client secret as key),
    Confluent Cloud (`confluent.keyId`, a BillingAdmin service account's Cloud API key secret as key)
    and Vercel (`vercel.teamId`, a team-scoped token as key). Confluent and Vercel offer no read-only
    billing credential: theirs can also change billing settings, and Pleaxy only reads with it. Seats
    the provider's pre-created supplier row. Counts toward the plan's provider limit. 'create' on
    suppliers.

    Args:
        body (CreateAiProviderInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiProvider | ApiError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAiProviderInput,
) -> Response[AiProvider | ApiError]:
    """[Buyer] Connect a direct AI provider whose connector is switched on. OpenAI, Anthropic and Mistral
    take a read-only admin key, checked with one read before anything is saved and then stored KMS-
    encrypted; Snowflake gets a key pair Pleaxy generates, returned pending with its public key to
    assign to the service user (sync then finishes connecting). Seat tools read only the month's active
    users for the seat check: Cursor (an Admin API key), Slack (a workspace admin's xoxp- user token
    with the admin scope) and Zoom (a Server-to-Server OAuth app: `zoom.accountId` and `zoom.clientId`,
    the client secret as key). Usage-billed suppliers read only the month's billed total, for the
    invoice check: Datadog (`datadog.site` and `datadog.apiKey`, a service account's application key
    scoped to usage_read and billing_read as key), Twilio (`twilio.accountSid` and `twilio.keySid`, a
    restricted key's secret with Usage Records read as key), MongoDB Atlas (`mongodb.orgId` and
    `mongodb.clientId`, an Organization Billing Viewer service account's client secret as key),
    Confluent Cloud (`confluent.keyId`, a BillingAdmin service account's Cloud API key secret as key)
    and Vercel (`vercel.teamId`, a team-scoped token as key). Confluent and Vercel offer no read-only
    billing credential: theirs can also change billing settings, and Pleaxy only reads with it. Seats
    the provider's pre-created supplier row. Counts toward the plan's provider limit. 'create' on
    suppliers.

    Args:
        body (CreateAiProviderInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiProvider | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateAiProviderInput,
) -> AiProvider | ApiError | None:
    """[Buyer] Connect a direct AI provider whose connector is switched on. OpenAI, Anthropic and Mistral
    take a read-only admin key, checked with one read before anything is saved and then stored KMS-
    encrypted; Snowflake gets a key pair Pleaxy generates, returned pending with its public key to
    assign to the service user (sync then finishes connecting). Seat tools read only the month's active
    users for the seat check: Cursor (an Admin API key), Slack (a workspace admin's xoxp- user token
    with the admin scope) and Zoom (a Server-to-Server OAuth app: `zoom.accountId` and `zoom.clientId`,
    the client secret as key). Usage-billed suppliers read only the month's billed total, for the
    invoice check: Datadog (`datadog.site` and `datadog.apiKey`, a service account's application key
    scoped to usage_read and billing_read as key), Twilio (`twilio.accountSid` and `twilio.keySid`, a
    restricted key's secret with Usage Records read as key), MongoDB Atlas (`mongodb.orgId` and
    `mongodb.clientId`, an Organization Billing Viewer service account's client secret as key),
    Confluent Cloud (`confluent.keyId`, a BillingAdmin service account's Cloud API key secret as key)
    and Vercel (`vercel.teamId`, a team-scoped token as key). Confluent and Vercel offer no read-only
    billing credential: theirs can also change billing settings, and Pleaxy only reads with it. Seats
    the provider's pre-created supplier row. Counts toward the plan's provider limit. 'create' on
    suppliers.

    Args:
        body (CreateAiProviderInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiProvider | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
