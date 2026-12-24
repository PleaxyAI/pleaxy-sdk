from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.purchase_order import PurchaseOrder
from ...models.purchase_order_supplier_view import PurchaseOrderSupplierView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/purchase-orders",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:

            def _parse_response_200_item(
                data: object,
            ) -> PurchaseOrder | PurchaseOrderSupplierView:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_list_purchase_orders_item_type_0 = (
                        PurchaseOrder.from_dict(data)
                    )

                    return componentsschemas_list_purchase_orders_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_list_purchase_orders_item_type_1 = (
                    PurchaseOrderSupplierView.from_dict(data)
                )

                return componentsschemas_list_purchase_orders_item_type_1

            response_200_item = _parse_response_200_item(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]]:
    """[Both] List purchase orders - optionally scoped to a createdAt range via ?from=&to=. A Supplier
    caller gets a reduced view (see GetPurchaseOrder).

    Args:
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> ApiError | list[PurchaseOrder | PurchaseOrderSupplierView] | None:
    """[Both] List purchase orders - optionally scoped to a createdAt range via ?from=&to=. A Supplier
    caller gets a reduced view (see GetPurchaseOrder).

    Args:
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> Response[ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]]:
    """[Both] List purchase orders - optionally scoped to a createdAt range via ?from=&to=. A Supplier
    caller gets a reduced view (see GetPurchaseOrder).

    Args:
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
) -> ApiError | list[PurchaseOrder | PurchaseOrderSupplierView] | None:
    """[Both] List purchase orders - optionally scoped to a createdAt range via ?from=&to=. A Supplier
    caller gets a reduced view (see GetPurchaseOrder).

    Args:
        from_ (str | Unset):
        to (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[PurchaseOrder | PurchaseOrderSupplierView]
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
        )
    ).parsed
