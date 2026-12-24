from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.add_contract_clause_input import AddContractClauseInput
from ...models.api_error import ApiError
from ...models.contract import Contract
from ...types import Response


def _get_kwargs(
    contract_id: str,
    *,
    body: AddContractClauseInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/clauses".format(
            contract_id=quote(str(contract_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    body: AddContractClauseInput,
) -> Response[ApiError | Contract]:
    """[Buyer] Add a clause by hand - a discount, credit, minimum commitment, tiered pricing, an early-
    payment discount (`percent` off when paid by `payBy`), a cap on price increases (`capPercent` a
    year, or an `index` such as US CPI-U with `plusPercent`, `floorPercent`, `capPercent` and
    `reviewMonth`), a renewal's notice (`noticeDays`, `autoRenews`), payment terms by milestone
    (`milestones`, `milestonesNeedConfirmation`) or a termination clause (`noticeDays`,
    `convenienceWindows`) - to a contract that wasn't read from a document, or for a term its documents
    don't state. Takes the kind, a line saying what it is, and the kind's figures. A change of terms: it
    adds a version and asks the supplier's answer, and on a contract that requires the supplier's
    acceptance the clause takes effect only once accepted. Returns the contract.

    Args:
        contract_id (str):
        body (AddContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddContractClauseInput,
) -> ApiError | Contract | None:
    """[Buyer] Add a clause by hand - a discount, credit, minimum commitment, tiered pricing, an early-
    payment discount (`percent` off when paid by `payBy`), a cap on price increases (`capPercent` a
    year, or an `index` such as US CPI-U with `plusPercent`, `floorPercent`, `capPercent` and
    `reviewMonth`), a renewal's notice (`noticeDays`, `autoRenews`), payment terms by milestone
    (`milestones`, `milestonesNeedConfirmation`) or a termination clause (`noticeDays`,
    `convenienceWindows`) - to a contract that wasn't read from a document, or for a term its documents
    don't state. Takes the kind, a line saying what it is, and the kind's figures. A change of terms: it
    adds a version and asks the supplier's answer, and on a contract that requires the supplier's
    acceptance the clause takes effect only once accepted. Returns the contract.

    Args:
        contract_id (str):
        body (AddContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | Contract
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddContractClauseInput,
) -> Response[ApiError | Contract]:
    """[Buyer] Add a clause by hand - a discount, credit, minimum commitment, tiered pricing, an early-
    payment discount (`percent` off when paid by `payBy`), a cap on price increases (`capPercent` a
    year, or an `index` such as US CPI-U with `plusPercent`, `floorPercent`, `capPercent` and
    `reviewMonth`), a renewal's notice (`noticeDays`, `autoRenews`), payment terms by milestone
    (`milestones`, `milestonesNeedConfirmation`) or a termination clause (`noticeDays`,
    `convenienceWindows`) - to a contract that wasn't read from a document, or for a term its documents
    don't state. Takes the kind, a line saying what it is, and the kind's figures. A change of terms: it
    adds a version and asks the supplier's answer, and on a contract that requires the supplier's
    acceptance the clause takes effect only once accepted. Returns the contract.

    Args:
        contract_id (str):
        body (AddContractClauseInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | Contract]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AddContractClauseInput,
) -> ApiError | Contract | None:
    """[Buyer] Add a clause by hand - a discount, credit, minimum commitment, tiered pricing, an early-
    payment discount (`percent` off when paid by `payBy`), a cap on price increases (`capPercent` a
    year, or an `index` such as US CPI-U with `plusPercent`, `floorPercent`, `capPercent` and
    `reviewMonth`), a renewal's notice (`noticeDays`, `autoRenews`), payment terms by milestone
    (`milestones`, `milestonesNeedConfirmation`) or a termination clause (`noticeDays`,
    `convenienceWindows`) - to a contract that wasn't read from a document, or for a term its documents
    don't state. Takes the kind, a line saying what it is, and the kind's figures. A change of terms: it
    adds a version and asks the supplier's answer, and on a contract that requires the supplier's
    acceptance the clause takes effect only once accepted. Returns the contract.

    Args:
        contract_id (str):
        body (AddContractClauseInput):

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
            body=body,
        )
    ).parsed
