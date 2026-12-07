from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contract import Contract
from ...models.contract_supplier_view import ContractSupplierView
from ...types import Response


def _get_kwargs(
    contract_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/contracts/{contract_id}".format(
            contract_id=contract_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union["Contract", "ContractSupplierView"]]:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> Union["Contract", "ContractSupplierView"]:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_get_contract_result_type_0 = Contract.from_dict(data)

                return componentsschemas_get_contract_result_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_get_contract_result_type_1 = (
                ContractSupplierView.from_dict(data)
            )

            return componentsschemas_get_contract_result_type_1

        response_200 = _parse_response_200(response.json())

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union["Contract", "ContractSupplierView"]]:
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
) -> Response[Union["Contract", "ContractSupplierView"]]:
    """[Both] Get a single contract. A Supplier caller gets a reduced view - no internal notes.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union['Contract', 'ContractSupplierView']]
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
) -> Optional[Union["Contract", "ContractSupplierView"]]:
    """[Both] Get a single contract. A Supplier caller gets a reduced view - no internal notes.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union['Contract', 'ContractSupplierView']
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union["Contract", "ContractSupplierView"]]:
    """[Both] Get a single contract. A Supplier caller gets a reduced view - no internal notes.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union['Contract', 'ContractSupplierView']]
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
) -> Optional[Union["Contract", "ContractSupplierView"]]:
    """[Both] Get a single contract. A Supplier caller gets a reduced view - no internal notes.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union['Contract', 'ContractSupplierView']
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
        )
    ).parsed
