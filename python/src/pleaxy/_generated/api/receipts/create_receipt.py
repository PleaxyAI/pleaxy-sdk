from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_receipt_input import CreateReceiptInput
from ...models.create_receipt_result_type_0 import CreateReceiptResultType0
from ...models.create_receipt_result_type_1 import CreateReceiptResultType1
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    *,
    body: CreateReceiptInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    params: Dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/purchase-orders/{po_id}/receipts".format(
            po_id=po_id,
        ),
        "params": params,
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union["CreateReceiptResultType0", "CreateReceiptResultType1"]]:
    if response.status_code == 201:

        def _parse_response_201(
            data: object,
        ) -> Union["CreateReceiptResultType0", "CreateReceiptResultType1"]:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_create_receipt_result_type_0 = (
                    CreateReceiptResultType0.from_dict(data)
                )

                return componentsschemas_create_receipt_result_type_0
            except:  # noqa: E722
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_create_receipt_result_type_1 = (
                CreateReceiptResultType1.from_dict(data)
            )

            return componentsschemas_create_receipt_result_type_1

        response_201 = _parse_response_201(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union["CreateReceiptResultType0", "CreateReceiptResultType1"]]:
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
    body: CreateReceiptInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[Union["CreateReceiptResultType0", "CreateReceiptResultType1"]]:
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
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union['CreateReceiptResultType0', 'CreateReceiptResultType1']]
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
    client: Union[AuthenticatedClient, Client],
    body: CreateReceiptInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[Union["CreateReceiptResultType0", "CreateReceiptResultType1"]]:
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
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union['CreateReceiptResultType0', 'CreateReceiptResultType1']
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
    client: Union[AuthenticatedClient, Client],
    body: CreateReceiptInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[Union["CreateReceiptResultType0", "CreateReceiptResultType1"]]:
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
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union['CreateReceiptResultType0', 'CreateReceiptResultType1']]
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
    client: Union[AuthenticatedClient, Client],
    body: CreateReceiptInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[Union["CreateReceiptResultType0", "CreateReceiptResultType1"]]:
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
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateReceiptInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union['CreateReceiptResultType0', 'CreateReceiptResultType1']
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
