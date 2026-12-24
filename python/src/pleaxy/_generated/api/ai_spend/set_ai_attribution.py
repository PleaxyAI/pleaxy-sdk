from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_attribution_response import AiAttributionResponse
from ...models.api_error import ApiError
from ...models.set_ai_attribution_input import SetAiAttributionInput
from ...types import Response


def _get_kwargs(
    *,
    body: SetAiAttributionInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/ai-spend/attribution",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiAttributionResponse | ApiError:
    if response.status_code == 200:
        response_200 = AiAttributionResponse.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiAttributionResponse | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiAttributionInput,
) -> Response[AiAttributionResponse | ApiError]:
    """[Buyer] Replaces every attribution rule, in order, from the version read (409 when someone saved
    since). A tag or label rule needs its key; the cost center must be one of the workspace's. An AWS
    tag or Google Cloud label rule makes the next sync split that account's AI lines by it. 'edit' on
    purchase orders.

    Args:
        body (SetAiAttributionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiAttributionResponse | ApiError]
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
    body: SetAiAttributionInput,
) -> AiAttributionResponse | ApiError | None:
    """[Buyer] Replaces every attribution rule, in order, from the version read (409 when someone saved
    since). A tag or label rule needs its key; the cost center must be one of the workspace's. An AWS
    tag or Google Cloud label rule makes the next sync split that account's AI lines by it. 'edit' on
    purchase orders.

    Args:
        body (SetAiAttributionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiAttributionResponse | ApiError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiAttributionInput,
) -> Response[AiAttributionResponse | ApiError]:
    """[Buyer] Replaces every attribution rule, in order, from the version read (409 when someone saved
    since). A tag or label rule needs its key; the cost center must be one of the workspace's. An AWS
    tag or Google Cloud label rule makes the next sync split that account's AI lines by it. 'edit' on
    purchase orders.

    Args:
        body (SetAiAttributionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiAttributionResponse | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiAttributionInput,
) -> AiAttributionResponse | ApiError | None:
    """[Buyer] Replaces every attribution rule, in order, from the version read (409 when someone saved
    since). A tag or label rule needs its key; the cost center must be one of the workspace's. An AWS
    tag or Google Cloud label rule makes the next sync split that account's AI lines by it. 'edit' on
    purchase orders.

    Args:
        body (SetAiAttributionInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiAttributionResponse | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
