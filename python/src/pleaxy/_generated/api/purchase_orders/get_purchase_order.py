from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.purchase_order import PurchaseOrder
from ...models.purchase_order_supplier_view import PurchaseOrderSupplierView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    *,
    buyer: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/purchase-orders/{po_id}".format(
            po_id=quote(str(po_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | PurchaseOrder | PurchaseOrderSupplierView:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> PurchaseOrder | PurchaseOrderSupplierView:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_get_purchase_order_result_type_0 = (
                    PurchaseOrder.from_dict(data)
                )

                return componentsschemas_get_purchase_order_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_get_purchase_order_result_type_1 = (
                PurchaseOrderSupplierView.from_dict(data)
            )

            return componentsschemas_get_purchase_order_result_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | PurchaseOrder | PurchaseOrderSupplierView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> Response[ApiError | PurchaseOrder | PurchaseOrderSupplierView]:
    """[Both] Get a single purchase order. A Supplier caller gets a reduced view - no
    costCenter/budgetOwner/buyerName/notes, no AWS sync state, and approval collapsed to a bare status.
    A Supplier whose id two buyers both issued gets 409 PO_ID_AMBIGUOUS and picks one with ?buyer=<buyer
    Workspace ID>.

    Args:
        po_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PurchaseOrder | PurchaseOrderSupplierView]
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
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> ApiError | PurchaseOrder | PurchaseOrderSupplierView | None:
    """[Both] Get a single purchase order. A Supplier caller gets a reduced view - no
    costCenter/budgetOwner/buyerName/notes, no AWS sync state, and approval collapsed to a bare status.
    A Supplier whose id two buyers both issued gets 409 PO_ID_AMBIGUOUS and picks one with ?buyer=<buyer
    Workspace ID>.

    Args:
        po_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PurchaseOrder | PurchaseOrderSupplierView
    """

    return sync_detailed(
        po_id=po_id,
        client=client,
        buyer=buyer,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> Response[ApiError | PurchaseOrder | PurchaseOrderSupplierView]:
    """[Both] Get a single purchase order. A Supplier caller gets a reduced view - no
    costCenter/budgetOwner/buyerName/notes, no AWS sync state, and approval collapsed to a bare status.
    A Supplier whose id two buyers both issued gets 409 PO_ID_AMBIGUOUS and picks one with ?buyer=<buyer
    Workspace ID>.

    Args:
        po_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | PurchaseOrder | PurchaseOrderSupplierView]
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
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> ApiError | PurchaseOrder | PurchaseOrderSupplierView | None:
    """[Both] Get a single purchase order. A Supplier caller gets a reduced view - no
    costCenter/budgetOwner/buyerName/notes, no AWS sync state, and approval collapsed to a bare status.
    A Supplier whose id two buyers both issued gets 409 PO_ID_AMBIGUOUS and picks one with ?buyer=<buyer
    Workspace ID>.

    Args:
        po_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | PurchaseOrder | PurchaseOrderSupplierView
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            client=client,
            buyer=buyer,
        )
    ).parsed
