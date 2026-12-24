from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_version_status import (
    ContractVersionStatus,
    check_contract_version_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_acknowledgement import ContractAcknowledgement
    from ..models.contract_term import ContractTerm
    from ..models.contract_version_price_increase_unchecked import (
        ContractVersionPriceIncreaseUnchecked,
    )
    from ..models.price_increase_finding import PriceIncreaseFinding


T = TypeVar("T", bound="ContractVersion")


@_attrs_define
class ContractVersion:
    """
    Attributes:
        contract_id (str | Unset):
        version (float | Unset):
        effective_from (str | Unset):
        created_at (str | Unset):
        created_by (str | Unset):
        changed_fields (list[str] | Unset):
        source_import_id (str | Unset):
        supplier_acknowledgement (ContractAcknowledgement | Unset):
        price_increases (list[PriceIncreaseFinding] | Unset):
        price_increase_unchecked (ContractVersionPriceIncreaseUnchecked | Unset):
        status (ContractVersionStatus | Unset):
        currency (str | Unset):
        tolerance_pct (float | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        total_cap_amount (float | Unset):
        terms (list[ContractTerm] | Unset):
    """

    contract_id: str | Unset = UNSET
    version: float | Unset = UNSET
    effective_from: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by: str | Unset = UNSET
    changed_fields: list[str] | Unset = UNSET
    source_import_id: str | Unset = UNSET
    supplier_acknowledgement: ContractAcknowledgement | Unset = UNSET
    price_increases: list[PriceIncreaseFinding] | Unset = UNSET
    price_increase_unchecked: ContractVersionPriceIncreaseUnchecked | Unset = UNSET
    status: ContractVersionStatus | Unset = UNSET
    currency: str | Unset = UNSET
    tolerance_pct: float | Unset = UNSET
    start_date: str | Unset = UNSET
    end_date: str | Unset = UNSET
    total_cap_amount: float | Unset = UNSET
    terms: list[ContractTerm] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract_id = self.contract_id

        version = self.version

        effective_from = self.effective_from

        created_at = self.created_at

        created_by = self.created_by

        changed_fields: list[str] | Unset = UNSET
        if not isinstance(self.changed_fields, Unset):
            changed_fields = self.changed_fields

        source_import_id = self.source_import_id

        supplier_acknowledgement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier_acknowledgement, Unset):
            supplier_acknowledgement = self.supplier_acknowledgement.to_dict()

        price_increases: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.price_increases, Unset):
            price_increases = []
            for price_increases_item_data in self.price_increases:
                price_increases_item = price_increases_item_data.to_dict()
                price_increases.append(price_increases_item)

        price_increase_unchecked: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price_increase_unchecked, Unset):
            price_increase_unchecked = self.price_increase_unchecked.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        currency = self.currency

        tolerance_pct = self.tolerance_pct

        start_date = self.start_date

        end_date = self.end_date

        total_cap_amount = self.total_cap_amount

        terms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.terms, Unset):
            terms = []
            for terms_item_data in self.terms:
                terms_item = terms_item_data.to_dict()
                terms.append(terms_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if version is not UNSET:
            field_dict["version"] = version
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if changed_fields is not UNSET:
            field_dict["changedFields"] = changed_fields
        if source_import_id is not UNSET:
            field_dict["sourceImportId"] = source_import_id
        if supplier_acknowledgement is not UNSET:
            field_dict["supplierAcknowledgement"] = supplier_acknowledgement
        if price_increases is not UNSET:
            field_dict["priceIncreases"] = price_increases
        if price_increase_unchecked is not UNSET:
            field_dict["priceIncreaseUnchecked"] = price_increase_unchecked
        if status is not UNSET:
            field_dict["status"] = status
        if currency is not UNSET:
            field_dict["currency"] = currency
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if total_cap_amount is not UNSET:
            field_dict["totalCapAmount"] = total_cap_amount
        if terms is not UNSET:
            field_dict["terms"] = terms

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contract_acknowledgement import ContractAcknowledgement
        from ..models.contract_term import ContractTerm
        from ..models.contract_version_price_increase_unchecked import (
            ContractVersionPriceIncreaseUnchecked,
        )
        from ..models.price_increase_finding import PriceIncreaseFinding

        d = dict(src_dict)
        contract_id = d.pop("contractId", UNSET)

        version = d.pop("version", UNSET)

        effective_from = d.pop("effectiveFrom", UNSET)

        created_at = d.pop("createdAt", UNSET)

        created_by = d.pop("createdBy", UNSET)

        changed_fields = cast(list[str], d.pop("changedFields", UNSET))

        source_import_id = d.pop("sourceImportId", UNSET)

        _supplier_acknowledgement = d.pop("supplierAcknowledgement", UNSET)
        supplier_acknowledgement: ContractAcknowledgement | Unset
        if isinstance(_supplier_acknowledgement, Unset):
            supplier_acknowledgement = UNSET
        else:
            supplier_acknowledgement = ContractAcknowledgement.from_dict(
                _supplier_acknowledgement
            )

        _price_increases = d.pop("priceIncreases", UNSET)
        price_increases: list[PriceIncreaseFinding] | Unset = UNSET
        if _price_increases is not UNSET:
            price_increases = []
            for price_increases_item_data in _price_increases:
                price_increases_item = PriceIncreaseFinding.from_dict(
                    price_increases_item_data
                )

                price_increases.append(price_increases_item)

        _price_increase_unchecked = d.pop("priceIncreaseUnchecked", UNSET)
        price_increase_unchecked: ContractVersionPriceIncreaseUnchecked | Unset
        if isinstance(_price_increase_unchecked, Unset):
            price_increase_unchecked = UNSET
        else:
            price_increase_unchecked = ContractVersionPriceIncreaseUnchecked.from_dict(
                _price_increase_unchecked
            )

        _status = d.pop("status", UNSET)
        status: ContractVersionStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_version_status(_status)

        currency = d.pop("currency", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        start_date = d.pop("startDate", UNSET)

        end_date = d.pop("endDate", UNSET)

        total_cap_amount = d.pop("totalCapAmount", UNSET)

        _terms = d.pop("terms", UNSET)
        terms: list[ContractTerm] | Unset = UNSET
        if _terms is not UNSET:
            terms = []
            for terms_item_data in _terms:
                terms_item = ContractTerm.from_dict(terms_item_data)

                terms.append(terms_item)

        contract_version = cls(
            contract_id=contract_id,
            version=version,
            effective_from=effective_from,
            created_at=created_at,
            created_by=created_by,
            changed_fields=changed_fields,
            source_import_id=source_import_id,
            supplier_acknowledgement=supplier_acknowledgement,
            price_increases=price_increases,
            price_increase_unchecked=price_increase_unchecked,
            status=status,
            currency=currency,
            tolerance_pct=tolerance_pct,
            start_date=start_date,
            end_date=end_date,
            total_cap_amount=total_cap_amount,
            terms=terms,
        )

        contract_version.additional_properties = d
        return contract_version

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
