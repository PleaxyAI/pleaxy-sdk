from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.buyer_credit_note_view import BuyerCreditNoteView
from ...models.supplier_credit_note_view import SupplierCreditNoteView
from ...types import Response


def _get_kwargs(
    credit_note_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/credit-notes/{credit_note_id}".format(
            credit_note_id=quote(str(credit_note_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BuyerCreditNoteView | SupplierCreditNoteView:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> BuyerCreditNoteView | SupplierCreditNoteView:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_get_credit_note_result_type_0 = (
                    SupplierCreditNoteView.from_dict(data)
                )

                return componentsschemas_get_credit_note_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_get_credit_note_result_type_1 = (
                BuyerCreditNoteView.from_dict(data)
            )

            return componentsschemas_get_credit_note_result_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]:
    """[Both] One credit note, with what it corrects, the PO balance it gave back, where its money went and
    what's left of it.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]
    """

    kwargs = _get_kwargs(
        credit_note_id=credit_note_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | BuyerCreditNoteView | SupplierCreditNoteView | None:
    """[Both] One credit note, with what it corrects, the PO balance it gave back, where its money went and
    what's left of it.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerCreditNoteView | SupplierCreditNoteView
    """

    return sync_detailed(
        credit_note_id=credit_note_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]:
    """[Both] One credit note, with what it corrects, the PO balance it gave back, where its money went and
    what's left of it.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]
    """

    kwargs = _get_kwargs(
        credit_note_id=credit_note_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_note_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | BuyerCreditNoteView | SupplierCreditNoteView | None:
    """[Both] One credit note, with what it corrects, the PO balance it gave back, where its money went and
    what's left of it.

    Args:
        credit_note_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerCreditNoteView | SupplierCreditNoteView
    """

    return (
        await asyncio_detailed(
            credit_note_id=credit_note_id,
            client=client,
        )
    ).parsed
