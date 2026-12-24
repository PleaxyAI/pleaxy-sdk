from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.acknowledge_contract_input import AcknowledgeContractInput
from ...models.api_error import ApiError
from ...models.contract_supplier_view import ContractSupplierView
from ...types import Response


def _get_kwargs(
    contract_id: str,
    *,
    body: AcknowledgeContractInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/acknowledge".format(
            contract_id=quote(str(contract_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ContractSupplierView:
    if response.status_code == 201:
        response_201 = ContractSupplierView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ContractSupplierView]:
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
    body: AcknowledgeContractInput,
) -> Response[ApiError | ContractSupplierView]:
    """[Supplier] Acknowledge the current version of a contract's terms. Only the version the contract
    shows as `acknowledgement.version` can be answered - an older one is a 409, as the terms changed. An
    answer can be changed. On a contract with `requireSupplierAcceptance`, acknowledging is accepting:
    the version applies from then on.

    Args:
        contract_id (str):
        body (AcknowledgeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ContractSupplierView]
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
    body: AcknowledgeContractInput,
) -> ApiError | ContractSupplierView | None:
    """[Supplier] Acknowledge the current version of a contract's terms. Only the version the contract
    shows as `acknowledgement.version` can be answered - an older one is a 409, as the terms changed. An
    answer can be changed. On a contract with `requireSupplierAcceptance`, acknowledging is accepting:
    the version applies from then on.

    Args:
        contract_id (str):
        body (AcknowledgeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ContractSupplierView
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
    body: AcknowledgeContractInput,
) -> Response[ApiError | ContractSupplierView]:
    """[Supplier] Acknowledge the current version of a contract's terms. Only the version the contract
    shows as `acknowledgement.version` can be answered - an older one is a 409, as the terms changed. An
    answer can be changed. On a contract with `requireSupplierAcceptance`, acknowledging is accepting:
    the version applies from then on.

    Args:
        contract_id (str):
        body (AcknowledgeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ContractSupplierView]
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
    body: AcknowledgeContractInput,
) -> ApiError | ContractSupplierView | None:
    """[Supplier] Acknowledge the current version of a contract's terms. Only the version the contract
    shows as `acknowledgement.version` can be answered - an older one is a 409, as the terms changed. An
    answer can be changed. On a contract with `requireSupplierAcceptance`, acknowledging is accepting:
    the version applies from then on.

    Args:
        contract_id (str):
        body (AcknowledgeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ContractSupplierView
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
            body=body,
        )
    ).parsed
