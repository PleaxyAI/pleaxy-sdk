from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contract import Contract
from ...types import Response


def _get_kwargs(
    contract_id: str,
    milestone_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/milestones/{milestone_id}/confirm".format(
            contract_id=contract_id,
            milestone_id=milestone_id,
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
    milestone_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Contract]:
    """[Buyer] Confirm a milestone of the contract's payment terms was delivered (`milestoneId` from its
    clause's `milestones`). Where the clause asks for confirmation, an invoice billing the milestone is
    held until it is; the contract's held invoices are checked again. Not a change of terms. Returns the
    contract.

    Args:
        contract_id (str):
        milestone_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        milestone_id=milestone_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    contract_id: str,
    milestone_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Contract]:
    """[Buyer] Confirm a milestone of the contract's payment terms was delivered (`milestoneId` from its
    clause's `milestones`). Where the clause asks for confirmation, an invoice billing the milestone is
    held until it is; the contract's held invoices are checked again. Not a change of terms. Returns the
    contract.

    Args:
        contract_id (str):
        milestone_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Contract
    """

    return sync_detailed(
        contract_id=contract_id,
        milestone_id=milestone_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    milestone_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Contract]:
    """[Buyer] Confirm a milestone of the contract's payment terms was delivered (`milestoneId` from its
    clause's `milestones`). Where the clause asks for confirmation, an invoice billing the milestone is
    held until it is; the contract's held invoices are checked again. Not a change of terms. Returns the
    contract.

    Args:
        contract_id (str):
        milestone_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        milestone_id=milestone_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    milestone_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Contract]:
    """[Buyer] Confirm a milestone of the contract's payment terms was delivered (`milestoneId` from its
    clause's `milestones`). Where the clause asks for confirmation, an invoice billing the milestone is
    held until it is; the contract's held invoices are checked again. Not a change of terms. Returns the
    contract.

    Args:
        contract_id (str):
        milestone_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Contract
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            milestone_id=milestone_id,
            client=client,
        )
    ).parsed
