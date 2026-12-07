from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contract import Contract
from ...types import Response


def _get_kwargs(
    contract_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/send-to-supplier".format(
            contract_id=contract_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Contract]:
    if response.status_code == 201:
        response_201 = Contract.from_dict(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Contract]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Contract]:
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
        Response[Contract]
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
    client: Union[AuthenticatedClient, Client],
) -> Optional[Contract]:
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
        Contract
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Contract]:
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
        Response[Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Contract]:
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
        Contract
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
        )
    ).parsed
