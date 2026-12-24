from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_renewal_rule import AiRenewalRule
from ...models.api_error import ApiError
from ...models.set_ai_renewal_rule_input import SetAiRenewalRuleInput
from ...types import Response


def _get_kwargs(
    *,
    body: SetAiRenewalRuleInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/ai-spend/renewal-rule",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiRenewalRule | ApiError:
    if response.status_code == 200:
        response_200 = AiRenewalRule.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiRenewalRule | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiRenewalRuleInput,
) -> Response[AiRenewalRule | ApiError]:
    """[Buyer] Switches the renewal automation rule on or off: on or after dayOfMonth (1-28, default 25),
    once a month, Pleaxy drafts next month's order for each open order with AI lines, at the forecast,
    as the person who switched it on. With draftUncovered, it also drafts an order for this month's
    spend no order covers, once per provider or account a month, from the 3rd, and tells that person the
    drafts are ready. Drafts are never submitted: a person reviews them and they go through the usual
    approval. Logged-in users only, 'create' on purchase orders.

    Args:
        body (SetAiRenewalRuleInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiRenewalRule | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiRenewalRuleInput,
) -> AiRenewalRule | ApiError | None:
    """[Buyer] Switches the renewal automation rule on or off: on or after dayOfMonth (1-28, default 25),
    once a month, Pleaxy drafts next month's order for each open order with AI lines, at the forecast,
    as the person who switched it on. With draftUncovered, it also drafts an order for this month's
    spend no order covers, once per provider or account a month, from the 3rd, and tells that person the
    drafts are ready. Drafts are never submitted: a person reviews them and they go through the usual
    approval. Logged-in users only, 'create' on purchase orders.

    Args:
        body (SetAiRenewalRuleInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiRenewalRule | ApiError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiRenewalRuleInput,
) -> Response[AiRenewalRule | ApiError]:
    """[Buyer] Switches the renewal automation rule on or off: on or after dayOfMonth (1-28, default 25),
    once a month, Pleaxy drafts next month's order for each open order with AI lines, at the forecast,
    as the person who switched it on. With draftUncovered, it also drafts an order for this month's
    spend no order covers, once per provider or account a month, from the 3rd, and tells that person the
    drafts are ready. Drafts are never submitted: a person reviews them and they go through the usual
    approval. Logged-in users only, 'create' on purchase orders.

    Args:
        body (SetAiRenewalRuleInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiRenewalRule | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SetAiRenewalRuleInput,
) -> AiRenewalRule | ApiError | None:
    """[Buyer] Switches the renewal automation rule on or off: on or after dayOfMonth (1-28, default 25),
    once a month, Pleaxy drafts next month's order for each open order with AI lines, at the forecast,
    as the person who switched it on. With draftUncovered, it also drafts an order for this month's
    spend no order covers, once per provider or account a month, from the 3rd, and tells that person the
    drafts are ready. Drafts are never submitted: a person reviews them and they go through the usual
    approval. Logged-in users only, 'create' on purchase orders.

    Args:
        body (SetAiRenewalRuleInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiRenewalRule | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
