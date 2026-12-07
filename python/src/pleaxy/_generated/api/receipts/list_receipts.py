from http import HTTPStatus
from typing import Any, Dict, List, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.receipt import Receipt
from ...models.supplier_receipt_view import SupplierReceiptView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    *,
    buyer: Union[Unset, str] = UNSET,
) -> Dict[str, Any]:
    params: Dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/purchase-orders/{po_id}/receipts".format(
            po_id=po_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[List[Union["Receipt", "SupplierReceiptView"]]]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:

            def _parse_response_200_item(
                data: object,
            ) -> Union["Receipt", "SupplierReceiptView"]:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_list_receipts_item_type_0 = Receipt.from_dict(
                        data
                    )

                    return componentsschemas_list_receipts_item_type_0
                except:  # noqa: E722
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_list_receipts_item_type_1 = (
                    SupplierReceiptView.from_dict(data)
                )

                return componentsschemas_list_receipts_item_type_1

            response_200_item = _parse_response_200_item(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[List[Union["Receipt", "SupplierReceiptView"]]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    buyer: Union[Unset, str] = UNSET,
) -> Response[List[Union["Receipt", "SupplierReceiptView"]]]:
    """[Both] The order's goods receipts and service entry sheets, newest first, reversed and rejected ones
    included. A Supplier caller sees what was confirmed and when, not who; it qualifies an id two buyers
    issued with ?buyer=<buyer Workspace ID>.

    Args:
        po_id (str):
        buyer (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[List[Union['Receipt', 'SupplierReceiptView']]]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        buyer=buyer,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    buyer: Union[Unset, str] = UNSET,
) -> Optional[List[Union["Receipt", "SupplierReceiptView"]]]:
    """[Both] The order's goods receipts and service entry sheets, newest first, reversed and rejected ones
    included. A Supplier caller sees what was confirmed and when, not who; it qualifies an id two buyers
    issued with ?buyer=<buyer Workspace ID>.

    Args:
        po_id (str):
        buyer (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        List[Union['Receipt', 'SupplierReceiptView']]
    """

    return sync_detailed(
        po_id=po_id,
        client=client,
        buyer=buyer,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    buyer: Union[Unset, str] = UNSET,
) -> Response[List[Union["Receipt", "SupplierReceiptView"]]]:
    """[Both] The order's goods receipts and service entry sheets, newest first, reversed and rejected ones
    included. A Supplier caller sees what was confirmed and when, not who; it qualifies an id two buyers
    issued with ?buyer=<buyer Workspace ID>.

    Args:
        po_id (str):
        buyer (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[List[Union['Receipt', 'SupplierReceiptView']]]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        buyer=buyer,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    buyer: Union[Unset, str] = UNSET,
) -> Optional[List[Union["Receipt", "SupplierReceiptView"]]]:
    """[Both] The order's goods receipts and service entry sheets, newest first, reversed and rejected ones
    included. A Supplier caller sees what was confirmed and when, not who; it qualifies an id two buyers
    issued with ?buyer=<buyer Workspace ID>.

    Args:
        po_id (str):
        buyer (Union[Unset, str]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        List[Union['Receipt', 'SupplierReceiptView']]
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            client=client,
            buyer=buyer,
        )
    ).parsed
