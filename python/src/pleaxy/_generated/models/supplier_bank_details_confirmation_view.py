from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_bank_details_confirmation_view_changed_fields_item import (
    SupplierBankDetailsConfirmationViewChangedFieldsItem,
    check_supplier_bank_details_confirmation_view_changed_fields_item,
)
from ..models.supplier_bank_details_confirmation_view_confirmed_via import (
    SupplierBankDetailsConfirmationViewConfirmedVia,
    check_supplier_bank_details_confirmation_view_confirmed_via,
)
from ..models.supplier_bank_details_confirmation_view_status import (
    SupplierBankDetailsConfirmationViewStatus,
    check_supplier_bank_details_confirmation_view_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_bank_details_confirmation_view_dispute import (
        SupplierBankDetailsConfirmationViewDispute,
    )


T = TypeVar("T", bound="SupplierBankDetailsConfirmationView")


@_attrs_define
class SupplierBankDetailsConfirmationView:
    """
    Attributes:
        status (SupplierBankDetailsConfirmationViewStatus | Unset):
        requested_at (str | Unset):
        supplier_can_confirm (bool | Unset):
        confirmed_via (SupplierBankDetailsConfirmationViewConfirmedVia | Unset):
        confirmed_at (str | Unset):
        confirmed_by_name (str | Unset):
        dispute (SupplierBankDetailsConfirmationViewDispute | Unset):
        changed_fields (list[SupplierBankDetailsConfirmationViewChangedFieldsItem] | Unset):
    """

    status: SupplierBankDetailsConfirmationViewStatus | Unset = UNSET
    requested_at: str | Unset = UNSET
    supplier_can_confirm: bool | Unset = UNSET
    confirmed_via: SupplierBankDetailsConfirmationViewConfirmedVia | Unset = UNSET
    confirmed_at: str | Unset = UNSET
    confirmed_by_name: str | Unset = UNSET
    dispute: SupplierBankDetailsConfirmationViewDispute | Unset = UNSET
    changed_fields: (
        list[SupplierBankDetailsConfirmationViewChangedFieldsItem] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        requested_at = self.requested_at

        supplier_can_confirm = self.supplier_can_confirm

        confirmed_via: str | Unset = UNSET
        if not isinstance(self.confirmed_via, Unset):
            confirmed_via = self.confirmed_via

        confirmed_at = self.confirmed_at

        confirmed_by_name = self.confirmed_by_name

        dispute: dict[str, Any] | Unset = UNSET
        if not isinstance(self.dispute, Unset):
            dispute = self.dispute.to_dict()

        changed_fields: list[str] | Unset = UNSET
        if not isinstance(self.changed_fields, Unset):
            changed_fields = []
            for changed_fields_item_data in self.changed_fields:
                changed_fields_item: str = changed_fields_item_data
                changed_fields.append(changed_fields_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if requested_at is not UNSET:
            field_dict["requestedAt"] = requested_at
        if supplier_can_confirm is not UNSET:
            field_dict["supplierCanConfirm"] = supplier_can_confirm
        if confirmed_via is not UNSET:
            field_dict["confirmedVia"] = confirmed_via
        if confirmed_at is not UNSET:
            field_dict["confirmedAt"] = confirmed_at
        if confirmed_by_name is not UNSET:
            field_dict["confirmedByName"] = confirmed_by_name
        if dispute is not UNSET:
            field_dict["dispute"] = dispute
        if changed_fields is not UNSET:
            field_dict["changedFields"] = changed_fields

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supplier_bank_details_confirmation_view_dispute import (
            SupplierBankDetailsConfirmationViewDispute,
        )

        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: SupplierBankDetailsConfirmationViewStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_bank_details_confirmation_view_status(_status)

        requested_at = d.pop("requestedAt", UNSET)

        supplier_can_confirm = d.pop("supplierCanConfirm", UNSET)

        _confirmed_via = d.pop("confirmedVia", UNSET)
        confirmed_via: SupplierBankDetailsConfirmationViewConfirmedVia | Unset
        if isinstance(_confirmed_via, Unset):
            confirmed_via = UNSET
        else:
            confirmed_via = check_supplier_bank_details_confirmation_view_confirmed_via(
                _confirmed_via
            )

        confirmed_at = d.pop("confirmedAt", UNSET)

        confirmed_by_name = d.pop("confirmedByName", UNSET)

        _dispute = d.pop("dispute", UNSET)
        dispute: SupplierBankDetailsConfirmationViewDispute | Unset
        if isinstance(_dispute, Unset):
            dispute = UNSET
        else:
            dispute = SupplierBankDetailsConfirmationViewDispute.from_dict(_dispute)

        _changed_fields = d.pop("changedFields", UNSET)
        changed_fields: (
            list[SupplierBankDetailsConfirmationViewChangedFieldsItem] | Unset
        ) = UNSET
        if _changed_fields is not UNSET:
            changed_fields = []
            for changed_fields_item_data in _changed_fields:
                changed_fields_item = (
                    check_supplier_bank_details_confirmation_view_changed_fields_item(
                        changed_fields_item_data
                    )
                )

                changed_fields.append(changed_fields_item)

        supplier_bank_details_confirmation_view = cls(
            status=status,
            requested_at=requested_at,
            supplier_can_confirm=supplier_can_confirm,
            confirmed_via=confirmed_via,
            confirmed_at=confirmed_at,
            confirmed_by_name=confirmed_by_name,
            dispute=dispute,
            changed_fields=changed_fields,
        )

        supplier_bank_details_confirmation_view.additional_properties = d
        return supplier_bank_details_confirmation_view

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
