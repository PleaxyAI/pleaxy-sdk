from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetAiSpendLimitInput")


@_attrs_define
class SetAiSpendLimitInput:
    """
    Attributes:
        invoicer_id (str): The invoicer the order covers: a cloud connection or AI provider id with a limits credential.
        target (str | Unset): OpenAI: the project (proj_...). Anthropic: the workspace (wrkspc_...). Google Cloud: the
            project id, for a spend cap.
        deny (bool | Unset): Stop spend at the ceiling where the provider can (default true); false only alerts.
    """

    invoicer_id: str
    target: str | Unset = UNSET
    deny: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoicer_id = self.invoicer_id

        target = self.target

        deny = self.deny

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "invoicerId": invoicer_id,
            }
        )
        if target is not UNSET:
            field_dict["target"] = target
        if deny is not UNSET:
            field_dict["deny"] = deny

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoicer_id = d.pop("invoicerId")

        target = d.pop("target", UNSET)

        deny = d.pop("deny", UNSET)

        set_ai_spend_limit_input = cls(
            invoicer_id=invoicer_id,
            target=target,
            deny=deny,
        )

        set_ai_spend_limit_input.additional_properties = d
        return set_ai_spend_limit_input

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
