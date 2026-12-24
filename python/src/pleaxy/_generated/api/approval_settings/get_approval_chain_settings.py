from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.approval_chain_settings import ApprovalChainSettings
from ...types import Response


def _get_kwargs(
    process: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/approval-chains/{process}".format(
            process=quote(str(process), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ApprovalChainSettings:
    if response.status_code == 200:
        response_200 = ApprovalChainSettings.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ApprovalChainSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    process: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ApprovalChainSettings]:
    """[Buyer] Get the configured approval chain for a process

    Args:
        process (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApprovalChainSettings]
    """

    kwargs = _get_kwargs(
        process=process,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    process: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ApprovalChainSettings | None:
    """[Buyer] Get the configured approval chain for a process

    Args:
        process (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApprovalChainSettings
    """

    return sync_detailed(
        process=process,
        client=client,
    ).parsed


async def asyncio_detailed(
    process: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | ApprovalChainSettings]:
    """[Buyer] Get the configured approval chain for a process

    Args:
        process (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ApprovalChainSettings]
    """

    kwargs = _get_kwargs(
        process=process,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    process: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | ApprovalChainSettings | None:
    """[Buyer] Get the configured approval chain for a process

    Args:
        process (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ApprovalChainSettings
    """

    return (
        await asyncio_detailed(
            process=process,
            client=client,
        )
    ).parsed
