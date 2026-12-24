from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_spend_limit import AiSpendLimit
from ...models.api_error import ApiError
from ...models.set_ai_spend_limit_input import SetAiSpendLimitInput
from ...types import Response


def _get_kwargs(
    po_id: str,
    line_no: float,
    *,
    body: SetAiSpendLimitInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/ai-spend/limits/{po_id}/{line_no}".format(
            po_id=quote(str(po_id), safe=""),
            line_no=quote(str(line_no), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiSpendLimit | ApiError:
    if response.status_code == 200:
        response_200 = AiSpendLimit.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiSpendLimit | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    line_no: float,
    *,
    client: AuthenticatedClient | Client,
    body: SetAiSpendLimitInput,
) -> Response[AiSpendLimit | ApiError]:
    """[Buyer] Sets an approved order line's amount as its invoicer's spending ceiling for the month (AWS
    Budgets, an OpenAI project limit, an Anthropic workspace limit, a Google Cloud budget or spend cap,
    an Azure budget), reads it back and records the write. Refused below the month to date, with the
    figures. Raising the line raises it; closing the order removes it. An agent's call is a request the
    person confirms. 'edit' on purchase orders.

    Args:
        po_id (str):
        line_no (float):
        body (SetAiSpendLimitInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSpendLimit | ApiError]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        line_no=line_no,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    line_no: float,
    *,
    client: AuthenticatedClient | Client,
    body: SetAiSpendLimitInput,
) -> AiSpendLimit | ApiError | None:
    """[Buyer] Sets an approved order line's amount as its invoicer's spending ceiling for the month (AWS
    Budgets, an OpenAI project limit, an Anthropic workspace limit, a Google Cloud budget or spend cap,
    an Azure budget), reads it back and records the write. Refused below the month to date, with the
    figures. Raising the line raises it; closing the order removes it. An agent's call is a request the
    person confirms. 'edit' on purchase orders.

    Args:
        po_id (str):
        line_no (float):
        body (SetAiSpendLimitInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSpendLimit | ApiError
    """

    return sync_detailed(
        po_id=po_id,
        line_no=line_no,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    line_no: float,
    *,
    client: AuthenticatedClient | Client,
    body: SetAiSpendLimitInput,
) -> Response[AiSpendLimit | ApiError]:
    """[Buyer] Sets an approved order line's amount as its invoicer's spending ceiling for the month (AWS
    Budgets, an OpenAI project limit, an Anthropic workspace limit, a Google Cloud budget or spend cap,
    an Azure budget), reads it back and records the write. Refused below the month to date, with the
    figures. Raising the line raises it; closing the order removes it. An agent's call is a request the
    person confirms. 'edit' on purchase orders.

    Args:
        po_id (str):
        line_no (float):
        body (SetAiSpendLimitInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSpendLimit | ApiError]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        line_no=line_no,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    line_no: float,
    *,
    client: AuthenticatedClient | Client,
    body: SetAiSpendLimitInput,
) -> AiSpendLimit | ApiError | None:
    """[Buyer] Sets an approved order line's amount as its invoicer's spending ceiling for the month (AWS
    Budgets, an OpenAI project limit, an Anthropic workspace limit, a Google Cloud budget or spend cap,
    an Azure budget), reads it back and records the write. Refused below the month to date, with the
    figures. Raising the line raises it; closing the order removes it. An agent's call is a request the
    person confirms. 'edit' on purchase orders.

    Args:
        po_id (str):
        line_no (float):
        body (SetAiSpendLimitInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSpendLimit | ApiError
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            line_no=line_no,
            client=client,
            body=body,
        )
    ).parsed
