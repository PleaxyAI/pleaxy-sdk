from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_receipt_input import CreateReceiptInput
from ...models.create_receipt_result_type_0 import CreateReceiptResultType0
from ...models.create_receipt_result_type_1 import CreateReceiptResultType1
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    *,
    body: CreateReceiptInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    params: dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/purchase-orders/{po_id}/receipts".format(
            po_id=quote(str(po_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | CreateReceiptResultType0 | CreateReceiptResultType1:
    if response.status_code == 201:

        def _parse_response_201(
            data: object,
        ) -> CreateReceiptResultType0 | CreateReceiptResultType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_create_receipt_result_type_0 = (
                    CreateReceiptResultType0.from_dict(data)
                )

                return componentsschemas_create_receipt_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_create_receipt_result_type_1 = (
                CreateReceiptResultType1.from_dict(data)
            )

            return componentsschemas_create_receipt_result_type_1

        response_201 = _parse_response_201(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | CreateReceiptResultType0 | CreateReceiptResultType1]:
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
    body: CreateReceiptInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | CreateReceiptResultType0 | CreateReceiptResultType1]:
    """[Both] Confirm what was received on the order: a goods receipt for goods lines, a service entry
    sheet for service lines (one kind per receipt). Each line says how much: qty on a line ordered by
    quantity, amount on one ordered by amount. A Buyer caller: the order's receiver, whoever raised it,
    or someone who can edit purchase orders; a goods receipt, or a sheet the receiver enters, is
    approved as it is saved, any other sheet waits for the receiver. A Supplier caller sends a service
    entry sheet (service lines only), which waits for the buyer's approval unless the buyer auto-
    approves sheets that small; ?buyer= as for GetPurchaseOrder. Returns the receipt and the order's
    received totals.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreateReceiptResultType0 | CreateReceiptResultType1]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateReceiptInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | CreateReceiptResultType0 | CreateReceiptResultType1 | None:
    """[Both] Confirm what was received on the order: a goods receipt for goods lines, a service entry
    sheet for service lines (one kind per receipt). Each line says how much: qty on a line ordered by
    quantity, amount on one ordered by amount. A Buyer caller: the order's receiver, whoever raised it,
    or someone who can edit purchase orders; a goods receipt, or a sheet the receiver enters, is
    approved as it is saved, any other sheet waits for the receiver. A Supplier caller sends a service
    entry sheet (service lines only), which waits for the buyer's approval unless the buyer auto-
    approves sheets that small; ?buyer= as for GetPurchaseOrder. Returns the receipt and the order's
    received totals.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreateReceiptResultType0 | CreateReceiptResultType1
    """

    return sync_detailed(
        po_id=po_id,
        client=client,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateReceiptInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | CreateReceiptResultType0 | CreateReceiptResultType1]:
    """[Both] Confirm what was received on the order: a goods receipt for goods lines, a service entry
    sheet for service lines (one kind per receipt). Each line says how much: qty on a line ordered by
    quantity, amount on one ordered by amount. A Buyer caller: the order's receiver, whoever raised it,
    or someone who can edit purchase orders; a goods receipt, or a sheet the receiver enters, is
    approved as it is saved, any other sheet waits for the receiver. A Supplier caller sends a service
    entry sheet (service lines only), which waits for the buyer's approval unless the buyer auto-
    approves sheets that small; ?buyer= as for GetPurchaseOrder. Returns the receipt and the order's
    received totals.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | CreateReceiptResultType0 | CreateReceiptResultType1]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateReceiptInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | CreateReceiptResultType0 | CreateReceiptResultType1 | None:
    """[Both] Confirm what was received on the order: a goods receipt for goods lines, a service entry
    sheet for service lines (one kind per receipt). Each line says how much: qty on a line ordered by
    quantity, amount on one ordered by amount. A Buyer caller: the order's receiver, whoever raised it,
    or someone who can edit purchase orders; a goods receipt, or a sheet the receiver enters, is
    approved as it is saved, any other sheet waits for the receiver. A Supplier caller sends a service
    entry sheet (service lines only), which waits for the buyer's approval unless the buyer auto-
    approves sheets that small; ?buyer= as for GetPurchaseOrder. Returns the receipt and the order's
    received totals.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | CreateReceiptResultType0 | CreateReceiptResultType1
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            client=client,
            body=body,
            buyer=buyer,
            idempotency_key=idempotency_key,
        )
    ).parsed
