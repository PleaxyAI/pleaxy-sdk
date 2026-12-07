from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contract_compliance_check import ContractComplianceCheck
from ...types import Response


def _get_kwargs(
    contract_id: str,
    invoice_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/recheck/{invoice_id}".format(
            contract_id=contract_id,
            invoice_id=invoice_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[ContractComplianceCheck]:
    if response.status_code == 201:
        response_201 = ContractComplianceCheck.from_dict(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ContractComplianceCheck]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    contract_id: str,
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[ContractComplianceCheck]:
    """[Buyer] Manually re-run the compliance check for one invoice

    Args:
        contract_id (str):
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractComplianceCheck]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        invoice_id=invoice_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    contract_id: str,
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[ContractComplianceCheck]:
    """[Buyer] Manually re-run the compliance check for one invoice

    Args:
        contract_id (str):
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractComplianceCheck
    """

    return sync_detailed(
        contract_id=contract_id,
        invoice_id=invoice_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[ContractComplianceCheck]:
    """[Buyer] Manually re-run the compliance check for one invoice

    Args:
        contract_id (str):
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContractComplianceCheck]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
        invoice_id=invoice_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[ContractComplianceCheck]:
    """[Buyer] Manually re-run the compliance check for one invoice

    Args:
        contract_id (str):
        invoice_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContractComplianceCheck
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            invoice_id=invoice_id,
            client=client,
        )
    ).parsed
