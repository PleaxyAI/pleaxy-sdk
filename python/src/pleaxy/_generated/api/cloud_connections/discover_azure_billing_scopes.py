from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.discover_azure_scopes_input import DiscoverAzureScopesInput
from ...types import Response


def _get_kwargs(
    *,
    body: DiscoverAzureScopesInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/cloud-connections/azure/discover",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ApiError:
    if response.status_code == 201:
        response_201 = response.json()
        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DiscoverAzureScopesInput,
) -> Response[Any | ApiError]:
    """[Buyer] Azure, when its connector is on: prove the tenant ID and app (client) ID the setup script
    printed, with an app-only token for this connection's own federated-credential audience, and read
    the given Microsoft Customer Agreement billing account and billing profile with it (the account list
    is empty for an app that holds only Billing profile reader). Only the person who started the setup
    may call it, and it counts against the same attempt limit and cooldown as verify. 404 while Azure is
    demo-only. 'create' on suppliers.

    Args:
        body (DiscoverAzureScopesInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError]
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
    body: DiscoverAzureScopesInput,
) -> Any | ApiError | None:
    """[Buyer] Azure, when its connector is on: prove the tenant ID and app (client) ID the setup script
    printed, with an app-only token for this connection's own federated-credential audience, and read
    the given Microsoft Customer Agreement billing account and billing profile with it (the account list
    is empty for an app that holds only Billing profile reader). Only the person who started the setup
    may call it, and it counts against the same attempt limit and cooldown as verify. 404 while Azure is
    demo-only. 'create' on suppliers.

    Args:
        body (DiscoverAzureScopesInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DiscoverAzureScopesInput,
) -> Response[Any | ApiError]:
    """[Buyer] Azure, when its connector is on: prove the tenant ID and app (client) ID the setup script
    printed, with an app-only token for this connection's own federated-credential audience, and read
    the given Microsoft Customer Agreement billing account and billing profile with it (the account list
    is empty for an app that holds only Billing profile reader). Only the person who started the setup
    may call it, and it counts against the same attempt limit and cooldown as verify. 404 while Azure is
    demo-only. 'create' on suppliers.

    Args:
        body (DiscoverAzureScopesInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DiscoverAzureScopesInput,
) -> Any | ApiError | None:
    """[Buyer] Azure, when its connector is on: prove the tenant ID and app (client) ID the setup script
    printed, with an app-only token for this connection's own federated-credential audience, and read
    the given Microsoft Customer Agreement billing account and billing profile with it (the account list
    is empty for an app that holds only Billing profile reader). Only the person who started the setup
    may call it, and it counts against the same attempt limit and cooldown as verify. 404 while Azure is
    demo-only. 'create' on suppliers.

    Args:
        body (DiscoverAzureScopesInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
