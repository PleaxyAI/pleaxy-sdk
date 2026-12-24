from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_draft_orders_result_scope import (
    AiDraftOrdersResultScope,
    check_ai_draft_orders_result_scope,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_draft_orders_result_drafts_item import (
        AiDraftOrdersResultDraftsItem,
    )
    from ..models.ai_draft_orders_result_skipped_item import (
        AiDraftOrdersResultSkippedItem,
    )


T = TypeVar("T", bound="AiDraftOrdersResult")


@_attrs_define
class AiDraftOrdersResult:
    """
    Attributes:
        period (str | Unset):
        scope (AiDraftOrdersResultScope | Unset):
        drafts (list[AiDraftOrdersResultDraftsItem] | Unset):
        skipped (list[AiDraftOrdersResultSkippedItem] | Unset):
    """

    period: str | Unset = UNSET
    scope: AiDraftOrdersResultScope | Unset = UNSET
    drafts: list[AiDraftOrdersResultDraftsItem] | Unset = UNSET
    skipped: list[AiDraftOrdersResultSkippedItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope

        drafts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.drafts, Unset):
            drafts = []
            for drafts_item_data in self.drafts:
                drafts_item = drafts_item_data.to_dict()
                drafts.append(drafts_item)

        skipped: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item = skipped_item_data.to_dict()
                skipped.append(skipped_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if scope is not UNSET:
            field_dict["scope"] = scope
        if drafts is not UNSET:
            field_dict["drafts"] = drafts
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_draft_orders_result_drafts_item import (
            AiDraftOrdersResultDraftsItem,
        )
        from ..models.ai_draft_orders_result_skipped_item import (
            AiDraftOrdersResultSkippedItem,
        )

        d = dict(src_dict)
        period = d.pop("period", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: AiDraftOrdersResultScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = check_ai_draft_orders_result_scope(_scope)

        _drafts = d.pop("drafts", UNSET)
        drafts: list[AiDraftOrdersResultDraftsItem] | Unset = UNSET
        if _drafts is not UNSET:
            drafts = []
            for drafts_item_data in _drafts:
                drafts_item = AiDraftOrdersResultDraftsItem.from_dict(drafts_item_data)

                drafts.append(drafts_item)

        _skipped = d.pop("skipped", UNSET)
        skipped: list[AiDraftOrdersResultSkippedItem] | Unset = UNSET
        if _skipped is not UNSET:
            skipped = []
            for skipped_item_data in _skipped:
                skipped_item = AiDraftOrdersResultSkippedItem.from_dict(
                    skipped_item_data
                )

                skipped.append(skipped_item)

        ai_draft_orders_result = cls(
            period=period,
            scope=scope,
            drafts=drafts,
            skipped=skipped,
        )

        ai_draft_orders_result.additional_properties = d
        return ai_draft_orders_result

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
