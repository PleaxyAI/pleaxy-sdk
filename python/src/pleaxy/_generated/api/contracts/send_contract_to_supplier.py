from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.contract import Contract
from ...types import Response


def _get_kwargs(
    contract_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/send-to-supplier".format(
            contract_id=quote(str(contract_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | Contract:
    if response.status_code == 201:
        response_201 = Contract.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | Contract]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | Contract]:
    """[Buyer] Send an active contract's current terms to its supplier for an answer - for one never put to
    the supplier (from before acknowledgements, or linked when an invited supplier joined). While the
    answer is pending, reminds the supplier instead. A contract without a supplier account, or not
    active, is a 400; terms already answered are a 409 (amend the contract to put new ones).

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | Contract | None:
    """[Buyer] Send an active contract's current terms to its supplier for an answer - for one never put to
    the supplier (from before acknowledgements, or linked when an invited supplier joined). While the
    answer is pending, reminds the supplier instead. A contract without a supplier account, or not
    active, is a 400; terms already answered are a 409 (amend the contract to put new ones).

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | Contract
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | Contract]:
    """[Buyer] Send an active contract's current terms to its supplier for an answer - for one never put to
    the supplier (from before acknowledgements, or linked when an invited supplier joined). While the
    answer is pending, reminds the supplier instead. A contract without a supplier account, or not
    active, is a 400; terms already answered are a 409 (amend the contract to put new ones).

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | Contract | None:
    """[Buyer] Send an active contract's current terms to its supplier for an answer - for one never put to
    the supplier (from before acknowledgements, or linked when an invited supplier joined). While the
    answer is pending, reminds the supplier instead. A contract without a supplier account, or not
    active, is a 400; terms already answered are a 409 (amend the contract to put new ones).

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | Contract
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
        )
    ).parsed
