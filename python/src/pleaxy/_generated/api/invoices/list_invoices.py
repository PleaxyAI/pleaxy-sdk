from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.list_invoices_item_buyer_credit_note import (
    ListInvoicesItemBuyerCreditNote,
)
from ...models.list_invoices_item_buyer_invoice import ListInvoicesItemBuyerInvoice
from ...models.list_invoices_item_supplier_credit_note import (
    ListInvoicesItemSupplierCreditNote,
)
from ...models.list_invoices_item_supplier_invoice import (
    ListInvoicesItemSupplierInvoice,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    document_type: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["documentType"] = document_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/invoices",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ApiError
    | list[
        ListInvoicesItemBuyerCreditNote
        | ListInvoicesItemBuyerInvoice
        | ListInvoicesItemSupplierCreditNote
        | ListInvoicesItemSupplierInvoice
    ]
):
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:

            def _parse_response_200_item(
                data: object,
            ) -> (
                ListInvoicesItemBuyerCreditNote
                | ListInvoicesItemBuyerInvoice
                | ListInvoicesItemSupplierCreditNote
                | ListInvoicesItemSupplierInvoice
            ):
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_list_invoices_item_type_0 = (
                        ListInvoicesItemBuyerInvoice.from_dict(data)
                    )

                    return componentsschemas_list_invoices_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_list_invoices_item_type_1 = (
                        ListInvoicesItemSupplierInvoice.from_dict(data)
                    )

                    return componentsschemas_list_invoices_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_list_invoices_item_type_2 = (
                        ListInvoicesItemSupplierCreditNote.from_dict(data)
                    )

                    return componentsschemas_list_invoices_item_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_list_invoices_item_type_3 = (
                    ListInvoicesItemBuyerCreditNote.from_dict(data)
                )

                return componentsschemas_list_invoices_item_type_3

            response_200_item = _parse_response_200_item(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ApiError
    | list[
        ListInvoicesItemBuyerCreditNote
        | ListInvoicesItemBuyerInvoice
        | ListInvoicesItemSupplierCreditNote
        | ListInvoicesItemSupplierInvoice
    ]
]:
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
    document_type: str | Unset = UNSET,
) -> Response[
    ApiError
    | list[
        ListInvoicesItemBuyerCreditNote
        | ListInvoicesItemBuyerInvoice
        | ListInvoicesItemSupplierCreditNote
        | ListInvoicesItemSupplierInvoice
    ]
]:
    """[Both] List invoices - optionally scoped to a createdAt range via ?from=&to=.
    ?documentType=credit_note lists credit notes instead, ?documentType=all both, newest first; every
    item carries documentType (default invoice). A Buyer caller gets the invoices it received; a
    Supplier caller gets the invoices it issued to its buyers, in a reduced view (see GetInvoice).

    Args:
        from_ (str | Unset):
        to (str | Unset):
        document_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[ListInvoicesItemBuyerCreditNote | ListInvoicesItemBuyerInvoice | ListInvoicesItemSupplierCreditNote | ListInvoicesItemSupplierInvoice]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        document_type=document_type,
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
    document_type: str | Unset = UNSET,
) -> (
    ApiError
    | list[
        ListInvoicesItemBuyerCreditNote
        | ListInvoicesItemBuyerInvoice
        | ListInvoicesItemSupplierCreditNote
        | ListInvoicesItemSupplierInvoice
    ]
    | None
):
    """[Both] List invoices - optionally scoped to a createdAt range via ?from=&to=.
    ?documentType=credit_note lists credit notes instead, ?documentType=all both, newest first; every
    item carries documentType (default invoice). A Buyer caller gets the invoices it received; a
    Supplier caller gets the invoices it issued to its buyers, in a reduced view (see GetInvoice).

    Args:
        from_ (str | Unset):
        to (str | Unset):
        document_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[ListInvoicesItemBuyerCreditNote | ListInvoicesItemBuyerInvoice | ListInvoicesItemSupplierCreditNote | ListInvoicesItemSupplierInvoice]
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        document_type=document_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    document_type: str | Unset = UNSET,
) -> Response[
    ApiError
    | list[
        ListInvoicesItemBuyerCreditNote
        | ListInvoicesItemBuyerInvoice
        | ListInvoicesItemSupplierCreditNote
        | ListInvoicesItemSupplierInvoice
    ]
]:
    """[Both] List invoices - optionally scoped to a createdAt range via ?from=&to=.
    ?documentType=credit_note lists credit notes instead, ?documentType=all both, newest first; every
    item carries documentType (default invoice). A Buyer caller gets the invoices it received; a
    Supplier caller gets the invoices it issued to its buyers, in a reduced view (see GetInvoice).

    Args:
        from_ (str | Unset):
        to (str | Unset):
        document_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[ListInvoicesItemBuyerCreditNote | ListInvoicesItemBuyerInvoice | ListInvoicesItemSupplierCreditNote | ListInvoicesItemSupplierInvoice]]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        document_type=document_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    document_type: str | Unset = UNSET,
) -> (
    ApiError
    | list[
        ListInvoicesItemBuyerCreditNote
        | ListInvoicesItemBuyerInvoice
        | ListInvoicesItemSupplierCreditNote
        | ListInvoicesItemSupplierInvoice
    ]
    | None
):
    """[Both] List invoices - optionally scoped to a createdAt range via ?from=&to=.
    ?documentType=credit_note lists credit notes instead, ?documentType=all both, newest first; every
    item carries documentType (default invoice). A Buyer caller gets the invoices it received; a
    Supplier caller gets the invoices it issued to its buyers, in a reduced view (see GetInvoice).

    Args:
        from_ (str | Unset):
        to (str | Unset):
        document_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[ListInvoicesItemBuyerCreditNote | ListInvoicesItemBuyerInvoice | ListInvoicesItemSupplierCreditNote | ListInvoicesItemSupplierInvoice]
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            document_type=document_type,
        )
    ).parsed
