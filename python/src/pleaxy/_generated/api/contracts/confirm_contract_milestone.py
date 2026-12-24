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
    milestone_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/milestones/{milestone_id}/confirm".format(
            contract_id=quote(str(contract_id), safe=""),
            milestone_id=quote(str(milestone_id), safe=""),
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
    milestone_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | Contract]:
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
        Response[ApiError | Contract]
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
    client: AuthenticatedClient | Client,
) -> ApiError | Contract | None:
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
        ApiError | Contract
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
    client: AuthenticatedClient | Client,
) -> Response[ApiError | Contract]:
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
        Response[ApiError | Contract]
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
    client: AuthenticatedClient | Client,
) -> ApiError | Contract | None:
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
        ApiError | Contract
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            milestone_id=milestone_id,
            client=client,
        )
    ).parsed
