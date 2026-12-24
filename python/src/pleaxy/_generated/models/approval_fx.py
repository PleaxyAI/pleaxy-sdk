from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_fx_source import ApprovalFxSource, check_approval_fx_source
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_fx_supplier_stated import ApprovalFxSupplierStated


T = TypeVar("T", bound="ApprovalFx")


@_attrs_define
class ApprovalFx:
    """
    Attributes:
        from_ (str | Unset):
        to (str | Unset):
        rate (float | Unset):
        source (ApprovalFxSource | Unset):
        as_of (str | Unset):
        control_amount (float | Unset):
        supplier_stated (ApprovalFxSupplierStated | Unset):
    """

    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    rate: float | Unset = UNSET
    source: ApprovalFxSource | Unset = UNSET
    as_of: str | Unset = UNSET
    control_amount: float | Unset = UNSET
    supplier_stated: ApprovalFxSupplierStated | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        rate = self.rate

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        as_of = self.as_of

        control_amount = self.control_amount

        supplier_stated: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier_stated, Unset):
            supplier_stated = self.supplier_stated.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if rate is not UNSET:
            field_dict["rate"] = rate
        if source is not UNSET:
            field_dict["source"] = source
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if control_amount is not UNSET:
            field_dict["controlAmount"] = control_amount
        if supplier_stated is not UNSET:
            field_dict["supplierStated"] = supplier_stated

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_fx_supplier_stated import ApprovalFxSupplierStated

        d = dict(src_dict)
        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        rate = d.pop("rate", UNSET)

        _source = d.pop("source", UNSET)
        source: ApprovalFxSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_approval_fx_source(_source)

        as_of = d.pop("asOf", UNSET)

        control_amount = d.pop("controlAmount", UNSET)

        _supplier_stated = d.pop("supplierStated", UNSET)
        supplier_stated: ApprovalFxSupplierStated | Unset
        if isinstance(_supplier_stated, Unset):
            supplier_stated = UNSET
        else:
            supplier_stated = ApprovalFxSupplierStated.from_dict(_supplier_stated)

        approval_fx = cls(
            from_=from_,
            to=to,
            rate=rate,
            source=source,
            as_of=as_of,
            control_amount=control_amount,
            supplier_stated=supplier_stated,
        )

        approval_fx.additional_properties = d
        return approval_fx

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
