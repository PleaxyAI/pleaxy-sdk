from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contract_supplier_view import ContractSupplierView
from ...models.dispute_contract_input import DisputeContractInput
from ...types import Response


def _get_kwargs(
    contract_id: str,
    *,
    body: DisputeContractInput,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/dispute".format(
            contract_id=contract_id,
        ),
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[ContractSupplierView]:
    if response.status_code == 201:
        response_201 = ContractSupplierView.from_dict(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ContractSupplierView]:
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
    body: DisputeContractInput,
) -> Response[ContractSupplierView]:
    """[Supplier] Dispute the current version of a contract's terms, with a reason the buyer sees. Same
    version rule as acknowledge.

    Args:
        contract_id (str):
        body (DisputeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractSupplierView]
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
    client: Union[AuthenticatedClient, Client],
    body: DisputeContractInput,
) -> Optional[ContractSupplierView]:
    """[Supplier] Dispute the current version of a contract's terms, with a reason the buyer sees. Same
    version rule as acknowledge.

    Args:
        contract_id (str):
        body (DisputeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractSupplierView
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: DisputeContractInput,
) -> Response[ContractSupplierView]:
    """[Supplier] Dispute the current version of a contract's terms, with a reason the buyer sees. Same
    version rule as acknowledge.

    Args:
        contract_id (str):
        body (DisputeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractSupplierView]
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
    client: Union[AuthenticatedClient, Client],
    body: DisputeContractInput,
) -> Optional[ContractSupplierView]:
    """[Supplier] Dispute the current version of a contract's terms, with a reason the buyer sees. Same
    version rule as acknowledge.

    Args:
        contract_id (str):
        body (DisputeContractInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractSupplierView
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
            body=body,
        )
    ).parsed
