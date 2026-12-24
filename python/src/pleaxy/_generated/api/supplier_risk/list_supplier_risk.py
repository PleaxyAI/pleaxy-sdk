from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.supplier_risk import SupplierRisk
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/supplier-risk",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | list[SupplierRisk]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = SupplierRisk.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | list[SupplierRisk]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | list[SupplierRisk]]:
    """[Buyer] Each supplier's risk: level ok|attention|blocked (blocked = a confirmed sanctions match;
    never a score), and its rows - bank (accounts waiting for approval), screening (status),
    flaggedAnswers (count) and missingDocuments (the questions' labels), each with a state
    ok|attention|blocked|none. A screening that isn't flagged shows as none here; read one supplier for
    its full screening and bank status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[SupplierRisk]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | list[SupplierRisk] | None:
    """[Buyer] Each supplier's risk: level ok|attention|blocked (blocked = a confirmed sanctions match;
    never a score), and its rows - bank (accounts waiting for approval), screening (status),
    flaggedAnswers (count) and missingDocuments (the questions' labels), each with a state
    ok|attention|blocked|none. A screening that isn't flagged shows as none here; read one supplier for
    its full screening and bank status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[SupplierRisk]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | list[SupplierRisk]]:
    """[Buyer] Each supplier's risk: level ok|attention|blocked (blocked = a confirmed sanctions match;
    never a score), and its rows - bank (accounts waiting for approval), screening (status),
    flaggedAnswers (count) and missingDocuments (the questions' labels), each with a state
    ok|attention|blocked|none. A screening that isn't flagged shows as none here; read one supplier for
    its full screening and bank status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[SupplierRisk]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | list[SupplierRisk] | None:
    """[Buyer] Each supplier's risk: level ok|attention|blocked (blocked = a confirmed sanctions match;
    never a score), and its rows - bank (accounts waiting for approval), screening (status),
    flaggedAnswers (count) and missingDocuments (the questions' labels), each with a state
    ok|attention|blocked|none. A screening that isn't flagged shows as none here; read one supplier for
    its full screening and bank status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[SupplierRisk]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
