from http import HTTPStatus
from typing import Any, Dict, List, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.contract import Contract
from ...models.contract_supplier_view import ContractSupplierView
from ...types import Response


def _get_kwargs() -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/contracts",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[List[Union["Contract", "ContractSupplierView"]]]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:

            def _parse_response_200_item(
                data: object,
            ) -> Union["Contract", "ContractSupplierView"]:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_list_contracts_item_type_0 = Contract.from_dict(
                        data
                    )

                    return componentsschemas_list_contracts_item_type_0
                except:  # noqa: E722
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_list_contracts_item_type_1 = (
                    ContractSupplierView.from_dict(data)
                )

                return componentsschemas_list_contracts_item_type_1

            response_200_item = _parse_response_200_item(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[List[Union["Contract", "ContractSupplierView"]]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[List[Union["Contract", "ContractSupplierView"]]]:
    """[Both] List contracts - a buyer's own, or a supplier's issued to them. A Supplier caller gets a
    reduced view (see get).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[List[Union['Contract', 'ContractSupplierView']]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[List[Union["Contract", "ContractSupplierView"]]]:
    """[Both] List contracts - a buyer's own, or a supplier's issued to them. A Supplier caller gets a
    reduced view (see get).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        List[Union['Contract', 'ContractSupplierView']]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[List[Union["Contract", "ContractSupplierView"]]]:
    """[Both] List contracts - a buyer's own, or a supplier's issued to them. A Supplier caller gets a
    reduced view (see get).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[List[Union['Contract', 'ContractSupplierView']]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[List[Union["Contract", "ContractSupplierView"]]]:
    """[Both] List contracts - a buyer's own, or a supplier's issued to them. A Supplier caller gets a
    reduced view (see get).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        List[Union['Contract', 'ContractSupplierView']]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
