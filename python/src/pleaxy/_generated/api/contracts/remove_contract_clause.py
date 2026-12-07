from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contract import Contract
from ...models.remove_contract_clause_input import RemoveContractClauseInput
from ...types import Response


def _get_kwargs(
    contract_id: str,
    index: float,
    *,
    body: RemoveContractClauseInput,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}

    _kwargs: Dict[str, Any] = {
        "method": "delete",
        "url": "/contracts/{contract_id}/clauses/{index}".format(
            contract_id=contract_id,
            index=index,
        ),
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Contract]:
    if response.status_code == 200:
        response_200 = Contract.from_dict(response.json())

        return response_200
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
    index: float,
    *,
    client: Union[AuthenticatedClient, Client],
    body: RemoveContractClauseInput,
) -> Response[Contract]:
    """[Buyer] Remove a clause that was added by hand. `index` is its place in the contract's `clauses`;
    `summary` must match it (409 if the clauses changed). A clause read from a document can't be removed
    (400): it records what the document says. A change of terms, like adding one: where the supplier
    must accept, a clause it had agreed to stays in force (`removedInVersion`) until it accepts the
    removal.

    Args:
        contract_id (str):
        index (float):
        body (RemoveContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        index=index,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    contract_id: str,
    index: float,
    *,
    client: Union[AuthenticatedClient, Client],
    body: RemoveContractClauseInput,
) -> Optional[Contract]:
    """[Buyer] Remove a clause that was added by hand. `index` is its place in the contract's `clauses`;
    `summary` must match it (409 if the clauses changed). A clause read from a document can't be removed
    (400): it records what the document says. A change of terms, like adding one: where the supplier
    must accept, a clause it had agreed to stays in force (`removedInVersion`) until it accepts the
    removal.

    Args:
        contract_id (str):
        index (float):
        body (RemoveContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Contract
    """

    return sync_detailed(
        contract_id=contract_id,
        index=index,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    index: float,
    *,
    client: Union[AuthenticatedClient, Client],
    body: RemoveContractClauseInput,
) -> Response[Contract]:
    """[Buyer] Remove a clause that was added by hand. `index` is its place in the contract's `clauses`;
    `summary` must match it (409 if the clauses changed). A clause read from a document can't be removed
    (400): it records what the document says. A change of terms, like adding one: where the supplier
    must accept, a clause it had agreed to stays in force (`removedInVersion`) until it accepts the
    removal.

    Args:
        contract_id (str):
        index (float):
        body (RemoveContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        index=index,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    index: float,
    *,
    client: Union[AuthenticatedClient, Client],
    body: RemoveContractClauseInput,
) -> Optional[Contract]:
    """[Buyer] Remove a clause that was added by hand. `index` is its place in the contract's `clauses`;
    `summary` must match it (409 if the clauses changed). A clause read from a document can't be removed
    (400): it records what the document says. A change of terms, like adding one: where the supplier
    must accept, a clause it had agreed to stays in force (`removedInVersion`) until it accepts the
    removal.

    Args:
        contract_id (str):
        index (float):
        body (RemoveContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Contract
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            index=index,
            client=client,
            body=body,
        )
    ).parsed
