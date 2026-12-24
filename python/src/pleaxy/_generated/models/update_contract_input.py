from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.update_contract_input_status import (
    UpdateContractInputStatus,
    check_update_contract_input_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_resale_input import ContractResaleInput
    from ..models.contract_term_input import ContractTermInput
    from ..models.due_rule_input import DueRuleInput


T = TypeVar("T", bound="UpdateContractInput")


@_attrs_define
class UpdateContractInput:
    """
    Attributes:
        supplier_region_id (str | Unset): regionId of the onboarded supplier org to link a not-yet-linked contract to.
            Compliance matches invoices to contracts by supplier account, so an unlinked contract only ever covers a
            supplier that isn't on Pleaxy. A linked contract can't be moved to another supplier, and a supplier you have no
            live connection to is refused (400).
        title (str | Unset):
        status (UpdateContractInputStatus | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        currency (str | Unset): ISO 4217, case-insensitive (stored uppercase). Every term must match it - send `terms`
            too when changing it.
        total_cap_amount (float | Unset):
        tolerance_pct (float | Unset):
        terms (list[ContractTermInput] | Unset):
        resale (ContractResaleInput | Unset):
        default_payment_terms_days (float | None | Unset): Default payment terms, Net N days (0–365); null clears them.
            Edited in place like the title: it only prefills new PO lines and invoices, so it adds no version, and POs and
            invoices already recorded keep their terms.
        payment_terms_rule (DueRuleInput | Unset):
        notes (str | Unset):
        require_supplier_acceptance (bool | Unset): Whether the supplier must accept each version of the terms before it
            applies. Edited in place (no new version). Switching it on keeps in force what the supplier already
            acknowledged, and sends terms it was never asked about. Only for a contract linked to a supplier account (400
            otherwise).
        require_supplier_acceptance_on_join (bool | Unset): For a contract not linked to a supplier account yet: whether
            linking it - when the invited supplier joins, or by hand - requires the supplier's acceptance from then on. 400
            on a linked contract, or with supplierRegionId in the same request.
        effective_from (str | Unset): YYYY-MM-DD: the first day a change to the terms, cap, tolerance, dates, status or
            currency applies - it's recorded as a new contract version, and invoices dated before it are still checked
            against the version before. Default today. Not for a change to the title or notes only.
        source_import_id (str | Unset): The contract import (an amendment PDF, scan or photo, read and reviewed) this
            change was saved from: kept with the contract and the version it creates.
    """

    supplier_region_id: str | Unset = UNSET
    title: str | Unset = UNSET
    status: UpdateContractInputStatus | Unset = UNSET
    start_date: str | Unset = UNSET
    end_date: str | Unset = UNSET
    currency: str | Unset = UNSET
    total_cap_amount: float | Unset = UNSET
    tolerance_pct: float | Unset = UNSET
    terms: list[ContractTermInput] | Unset = UNSET
    resale: ContractResaleInput | Unset = UNSET
    default_payment_terms_days: float | None | Unset = UNSET
    payment_terms_rule: DueRuleInput | Unset = UNSET
    notes: str | Unset = UNSET
    require_supplier_acceptance: bool | Unset = UNSET
    require_supplier_acceptance_on_join: bool | Unset = UNSET
    effective_from: str | Unset = UNSET
    source_import_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_region_id = self.supplier_region_id

        title = self.title

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        start_date = self.start_date

        end_date = self.end_date

        currency = self.currency

        total_cap_amount = self.total_cap_amount

        tolerance_pct = self.tolerance_pct

        terms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.terms, Unset):
            terms = []
            for terms_item_data in self.terms:
                terms_item = terms_item_data.to_dict()
                terms.append(terms_item)

        resale: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resale, Unset):
            resale = self.resale.to_dict()

        default_payment_terms_days: float | None | Unset
        if isinstance(self.default_payment_terms_days, Unset):
            default_payment_terms_days = UNSET
        else:
            default_payment_terms_days = self.default_payment_terms_days

        payment_terms_rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_terms_rule, Unset):
            payment_terms_rule = self.payment_terms_rule.to_dict()

        notes = self.notes

        require_supplier_acceptance = self.require_supplier_acceptance

        require_supplier_acceptance_on_join = self.require_supplier_acceptance_on_join

        effective_from = self.effective_from

        source_import_id = self.source_import_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_region_id is not UNSET:
            field_dict["supplierRegionId"] = supplier_region_id
        if title is not UNSET:
            field_dict["title"] = title
        if status is not UNSET:
            field_dict["status"] = status
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if currency is not UNSET:
            field_dict["currency"] = currency
        if total_cap_amount is not UNSET:
            field_dict["totalCapAmount"] = total_cap_amount
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
        if terms is not UNSET:
            field_dict["terms"] = terms
        if resale is not UNSET:
            field_dict["resale"] = resale
        if default_payment_terms_days is not UNSET:
            field_dict["defaultPaymentTermsDays"] = default_payment_terms_days
        if payment_terms_rule is not UNSET:
            field_dict["paymentTermsRule"] = payment_terms_rule
        if notes is not UNSET:
            field_dict["notes"] = notes
        if require_supplier_acceptance is not UNSET:
            field_dict["requireSupplierAcceptance"] = require_supplier_acceptance
        if require_supplier_acceptance_on_join is not UNSET:
            field_dict["requireSupplierAcceptanceOnJoin"] = (
                require_supplier_acceptance_on_join
            )
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if source_import_id is not UNSET:
            field_dict["sourceImportId"] = source_import_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contract_resale_input import ContractResaleInput
        from ..models.contract_term_input import ContractTermInput
        from ..models.due_rule_input import DueRuleInput

        d = dict(src_dict)
        supplier_region_id = d.pop("supplierRegionId", UNSET)

        title = d.pop("title", UNSET)

        _status = d.pop("status", UNSET)
        status: UpdateContractInputStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_update_contract_input_status(_status)

        start_date = d.pop("startDate", UNSET)

        end_date = d.pop("endDate", UNSET)

        currency = d.pop("currency", UNSET)

        total_cap_amount = d.pop("totalCapAmount", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        _terms = d.pop("terms", UNSET)
        terms: list[ContractTermInput] | Unset = UNSET
        if _terms is not UNSET:
            terms = []
            for terms_item_data in _terms:
                terms_item = ContractTermInput.from_dict(terms_item_data)

                terms.append(terms_item)

        _resale = d.pop("resale", UNSET)
        resale: ContractResaleInput | Unset
        if isinstance(_resale, Unset):
            resale = UNSET
        else:
            resale = ContractResaleInput.from_dict(_resale)

        def _parse_default_payment_terms_days(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        default_payment_terms_days = _parse_default_payment_terms_days(
            d.pop("defaultPaymentTermsDays", UNSET)
        )

        _payment_terms_rule = d.pop("paymentTermsRule", UNSET)
        payment_terms_rule: DueRuleInput | Unset
        if isinstance(_payment_terms_rule, Unset):
            payment_terms_rule = UNSET
        else:
            payment_terms_rule = DueRuleInput.from_dict(_payment_terms_rule)

        notes = d.pop("notes", UNSET)

        require_supplier_acceptance = d.pop("requireSupplierAcceptance", UNSET)

        require_supplier_acceptance_on_join = d.pop(
            "requireSupplierAcceptanceOnJoin", UNSET
        )

        effective_from = d.pop("effectiveFrom", UNSET)

        source_import_id = d.pop("sourceImportId", UNSET)

        update_contract_input = cls(
            supplier_region_id=supplier_region_id,
            title=title,
            status=status,
            start_date=start_date,
            end_date=end_date,
            currency=currency,
            total_cap_amount=total_cap_amount,
            tolerance_pct=tolerance_pct,
            terms=terms,
            resale=resale,
            default_payment_terms_days=default_payment_terms_days,
            payment_terms_rule=payment_terms_rule,
            notes=notes,
            require_supplier_acceptance=require_supplier_acceptance,
            require_supplier_acceptance_on_join=require_supplier_acceptance_on_join,
            effective_from=effective_from,
            source_import_id=source_import_id,
        )

        update_contract_input.additional_properties = d
        return update_contract_input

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
