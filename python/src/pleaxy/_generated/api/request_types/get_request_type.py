from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.request_type import RequestType
from ...types import Response


def _get_kwargs(
    type_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/request-types/{type_id}".format(
            type_id=quote(str(type_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | RequestType:
    if response.status_code == 200:
        response_200 = RequestType.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | RequestType]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    type_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | RequestType]:
    """[Buyer] One request type, active or not, with its intake form

    Args:
        type_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RequestType]
    """

    kwargs = _get_kwargs(
        type_id=type_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    type_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | RequestType | None:
    """[Buyer] One request type, active or not, with its intake form

    Args:
        type_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RequestType
    """

    return sync_detailed(
        type_id=type_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    type_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | RequestType]:
    """[Buyer] One request type, active or not, with its intake form

    Args:
        type_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RequestType]
    """

    kwargs = _get_kwargs(
        type_id=type_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    type_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | RequestType | None:
    """[Buyer] One request type, active or not, with its intake form

    Args:
        type_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RequestType
    """

    return (
        await asyncio_detailed(
            type_id=type_id,
            client=client,
        )
    ).parsed
