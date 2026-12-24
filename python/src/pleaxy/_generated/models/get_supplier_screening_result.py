from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_screening import SupplierScreening


T = TypeVar("T", bound="GetSupplierScreeningResult")


@_attrs_define
class GetSupplierScreeningResult:
    """
    Attributes:
        enabled (bool | Unset):
        screening (SupplierScreening | Unset):
    """

    enabled: bool | Unset = UNSET
    screening: SupplierScreening | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        screening: dict[str, Any] | Unset = UNSET
        if not isinstance(self.screening, Unset):
            screening = self.screening.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if screening is not UNSET:
            field_dict["screening"] = screening

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supplier_screening import SupplierScreening

        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        _screening = d.pop("screening", UNSET)
        screening: SupplierScreening | Unset
        if isinstance(_screening, Unset):
            screening = UNSET
        else:
            screening = SupplierScreening.from_dict(_screening)

        get_supplier_screening_result = cls(
            enabled=enabled,
            screening=screening,
        )

        get_supplier_screening_result.additional_properties = d
        return get_supplier_screening_result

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
