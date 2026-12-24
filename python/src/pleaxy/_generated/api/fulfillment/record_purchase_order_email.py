from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.inbound_email import InboundEmail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    email_id: str,
    *,
    buyer: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/purchase-orders/{po_id}/emails/{email_id}/record".format(
            po_id=quote(str(po_id), safe=""),
            email_id=quote(str(email_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | InboundEmail:
    if response.status_code == 200:
        response_200 = InboundEmail.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | InboundEmail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    email_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> Response[ApiError | InboundEmail]:
    """[Both] Record an email's draft (outcome draft or held) as the supplier's order confirmation or ship
    notice, from email, with the same checks as ConfirmPurchaseOrder and SendShipNotice. Answers the
    email with its decision. 409 EMAIL_DECIDED once recorded or dismissed, NOTHING_TO_RECORD for any
    other outcome; the fulfillment refusals (ORDER_NOT_OPEN, an unknown line) as those routes give them.

    Args:
        po_id (str):
        email_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InboundEmail]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        email_id=email_id,
        buyer=buyer,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    email_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> ApiError | InboundEmail | None:
    """[Both] Record an email's draft (outcome draft or held) as the supplier's order confirmation or ship
    notice, from email, with the same checks as ConfirmPurchaseOrder and SendShipNotice. Answers the
    email with its decision. 409 EMAIL_DECIDED once recorded or dismissed, NOTHING_TO_RECORD for any
    other outcome; the fulfillment refusals (ORDER_NOT_OPEN, an unknown line) as those routes give them.

    Args:
        po_id (str):
        email_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InboundEmail
    """

    return sync_detailed(
        po_id=po_id,
        email_id=email_id,
        client=client,
        buyer=buyer,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    email_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> Response[ApiError | InboundEmail]:
    """[Both] Record an email's draft (outcome draft or held) as the supplier's order confirmation or ship
    notice, from email, with the same checks as ConfirmPurchaseOrder and SendShipNotice. Answers the
    email with its decision. 409 EMAIL_DECIDED once recorded or dismissed, NOTHING_TO_RECORD for any
    other outcome; the fulfillment refusals (ORDER_NOT_OPEN, an unknown line) as those routes give them.

    Args:
        po_id (str):
        email_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InboundEmail]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        email_id=email_id,
        buyer=buyer,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    email_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> ApiError | InboundEmail | None:
    """[Both] Record an email's draft (outcome draft or held) as the supplier's order confirmation or ship
    notice, from email, with the same checks as ConfirmPurchaseOrder and SendShipNotice. Answers the
    email with its decision. 409 EMAIL_DECIDED once recorded or dismissed, NOTHING_TO_RECORD for any
    other outcome; the fulfillment refusals (ORDER_NOT_OPEN, an unknown line) as those routes give them.

    Args:
        po_id (str):
        email_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InboundEmail
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            email_id=email_id,
            client=client,
            buyer=buyer,
        )
    ).parsed
