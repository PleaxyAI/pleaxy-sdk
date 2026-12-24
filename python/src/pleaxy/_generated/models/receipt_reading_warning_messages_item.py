from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.receipt_reading_warning_messages_item_params import (
        ReceiptReadingWarningMessagesItemParams,
    )


T = TypeVar("T", bound="ReceiptReadingWarningMessagesItem")


@_attrs_define
class ReceiptReadingWarningMessagesItem:
    """
    Attributes:
        message_id (str | Unset):
        params (ReceiptReadingWarningMessagesItemParams | Unset):
    """

    message_id: str | Unset = UNSET
    params: ReceiptReadingWarningMessagesItemParams | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message_id = self.message_id

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.receipt_reading_warning_messages_item_params import (
            ReceiptReadingWarningMessagesItemParams,
        )

        d = dict(src_dict)
        message_id = d.pop("messageId", UNSET)

        _params = d.pop("params", UNSET)
        params: ReceiptReadingWarningMessagesItemParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ReceiptReadingWarningMessagesItemParams.from_dict(_params)

        receipt_reading_warning_messages_item = cls(
            message_id=message_id,
            params=params,
        )

        receipt_reading_warning_messages_item.additional_properties = d
        return receipt_reading_warning_messages_item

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
