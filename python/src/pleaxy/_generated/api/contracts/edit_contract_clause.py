from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.contract import Contract
from ...models.edit_contract_clause_input import EditContractClauseInput
from ...types import Response


def _get_kwargs(
    contract_id: str,
    index: float,
    *,
    body: EditContractClauseInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/contracts/{contract_id}/clauses/{index}".format(
            contract_id=quote(str(contract_id), safe=""),
            index=quote(str(index), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | Contract:
    if response.status_code == 200:
        response_200 = Contract.from_dict(response.json())

        return response_200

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
    index: float,
    *,
    client: AuthenticatedClient | Client,
    body: EditContractClauseInput,
) -> Response[ApiError | Contract]:
    """[Buyer] Enter a clause's figures by hand (tiers, a discount's percentage and exclusions, a fixed
    amount, a commitment's amount and period) - for one the reader missed, e.g. in a schedule or an
    image. `index` is the clause's place in the contract's `clauses`; `summary` must match it (409 if
    the clauses changed). Replaces the clause's figures; reading the documents again keeps them. A
    change of terms: it adds a version and asks the supplier's answer; where the supplier must accept,
    the figures it agreed to stay in force until it does.

    Args:
        contract_id (str):
        index (float):
        body (EditContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Contract]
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
    client: AuthenticatedClient | Client,
    body: EditContractClauseInput,
) -> ApiError | Contract | None:
    """[Buyer] Enter a clause's figures by hand (tiers, a discount's percentage and exclusions, a fixed
    amount, a commitment's amount and period) - for one the reader missed, e.g. in a schedule or an
    image. `index` is the clause's place in the contract's `clauses`; `summary` must match it (409 if
    the clauses changed). Replaces the clause's figures; reading the documents again keeps them. A
    change of terms: it adds a version and asks the supplier's answer; where the supplier must accept,
    the figures it agreed to stay in force until it does.

    Args:
        contract_id (str):
        index (float):
        body (EditContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | Contract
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
    client: AuthenticatedClient | Client,
    body: EditContractClauseInput,
) -> Response[ApiError | Contract]:
    """[Buyer] Enter a clause's figures by hand (tiers, a discount's percentage and exclusions, a fixed
    amount, a commitment's amount and period) - for one the reader missed, e.g. in a schedule or an
    image. `index` is the clause's place in the contract's `clauses`; `summary` must match it (409 if
    the clauses changed). Replaces the clause's figures; reading the documents again keeps them. A
    change of terms: it adds a version and asks the supplier's answer; where the supplier must accept,
    the figures it agreed to stay in force until it does.

    Args:
        contract_id (str):
        index (float):
        body (EditContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Contract]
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
    client: AuthenticatedClient | Client,
    body: EditContractClauseInput,
) -> ApiError | Contract | None:
    """[Buyer] Enter a clause's figures by hand (tiers, a discount's percentage and exclusions, a fixed
    amount, a commitment's amount and period) - for one the reader missed, e.g. in a schedule or an
    image. `index` is the clause's place in the contract's `clauses`; `summary` must match it (409 if
    the clauses changed). Replaces the clause's figures; reading the documents again keeps them. A
    change of terms: it adds a version and asks the supplier's answer; where the supplier must accept,
    the figures it agreed to stay in force until it does.

    Args:
        contract_id (str):
        index (float):
        body (EditContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | Contract
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            index=index,
            client=client,
            body=body,
        )
    ).parsed
