from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_contract_input_status import (
    CreateContractInputStatus,
    check_create_contract_input_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_resale_input import ContractResaleInput
    from ..models.contract_term_input import ContractTermInput
    from ..models.due_rule_input import DueRuleInput


T = TypeVar("T", bound="CreateContractInput")


@_attrs_define
class CreateContractInput:
    """
    Attributes:
        supplier_name (str): Supplier / counterparty name. With supplierConnectionId, the supplier record's name is used
            instead. Compliance matches invoices by the supplier's workspace or supplier record, and by this name only when
            the contract has neither.
        title (str):
        start_date (str):
        end_date (str):
        currency (str): ISO 4217, case-insensitive (stored uppercase). May differ from the region's currency; every term
            must match it.
        terms (list[ContractTermInput]):
        supplier_connection_id (str | Unset): The id of a supplier on your Suppliers list (not rejected) this contract
            is with - see GET .../suppliers. Invoices recorded for that supplier are checked against this contract by id.
            Not with supplierRegionId or supplierContactEmail.
        supplier_region_id (str | Unset): regionId of the onboarded supplier org this contract is with, if known. You
            must have a supplier connection to it that you haven't rejected; any other region is refused (400).
        supplier_contact_email (str | Unset): Contact email of a supplier that isn't on Pleaxy yet (no
            supplierRegionId). The supplier is invited with it when the contract is created, as an Other supplier on a PO
            is; the outcome is returned as supplierInvite.
        status (CreateContractInputStatus | Unset):
        total_cap_amount (float | Unset):
        tolerance_pct (float | Unset): The price tolerance, in percent. Left out: the workspace's contract settings'
            default (5% unless changed).
        resale (ContractResaleInput | Unset):
        default_payment_terms_days (float | Unset): Default payment terms, Net N days (0 = due on receipt, at most 365).
            Prefills the payment terms of PO lines raised under this contract and of invoices recorded against those POs;
            each PO and invoice can override them. Absent means Pleaxy's default (Net 30).
        payment_terms_rule (DueRuleInput | Unset):
        notes (str | Unset):
        require_supplier_acceptance (bool | Unset): Whether the supplier must accept the terms before they apply
            (default for a supplier on Pleaxy: the workspace's contract settings, true unless changed). Until it accepts,
            invoices aren't checked against the contract, its rates don't price the catalog, and no PO can be raised under
            it. Only for a supplier on Pleaxy: true on a contract without a supplier account is a 400, and such a contract
            never requires it.
        require_supplier_acceptance_on_join (bool | Unset): For a supplier not on Pleaxy yet: once it joins and the
            contract is linked to its account, require its acceptance before the terms apply. Default false - a contract
            with a supplier off Pleaxy was usually agreed outside it, so by default it keeps applying when the supplier
            joins (the supplier is still asked to acknowledge it). Only for a contract without a supplier account (400
            otherwise).
        source_import_id (str | Unset): The contract import (an uploaded PDF, scan or photo, read and reviewed) this was
            saved from: the document is kept with the contract and the version it creates.
    """

    supplier_name: str
    title: str
    start_date: str
    end_date: str
    currency: str
    terms: list[ContractTermInput]
    supplier_connection_id: str | Unset = UNSET
    supplier_region_id: str | Unset = UNSET
    supplier_contact_email: str | Unset = UNSET
    status: CreateContractInputStatus | Unset = UNSET
    total_cap_amount: float | Unset = UNSET
    tolerance_pct: float | Unset = UNSET
    resale: ContractResaleInput | Unset = UNSET
    default_payment_terms_days: float | Unset = UNSET
    payment_terms_rule: DueRuleInput | Unset = UNSET
    notes: str | Unset = UNSET
    require_supplier_acceptance: bool | Unset = UNSET
    require_supplier_acceptance_on_join: bool | Unset = UNSET
    source_import_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_name = self.supplier_name

        title = self.title

        start_date = self.start_date

        end_date = self.end_date

        currency = self.currency

        terms = []
        for terms_item_data in self.terms:
            terms_item = terms_item_data.to_dict()
            terms.append(terms_item)

        supplier_connection_id = self.supplier_connection_id

        supplier_region_id = self.supplier_region_id

        supplier_contact_email = self.supplier_contact_email

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        total_cap_amount = self.total_cap_amount

        tolerance_pct = self.tolerance_pct

        resale: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resale, Unset):
            resale = self.resale.to_dict()

        default_payment_terms_days = self.default_payment_terms_days

        payment_terms_rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_terms_rule, Unset):
            payment_terms_rule = self.payment_terms_rule.to_dict()

        notes = self.notes

        require_supplier_acceptance = self.require_supplier_acceptance

        require_supplier_acceptance_on_join = self.require_supplier_acceptance_on_join

        source_import_id = self.source_import_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "supplierName": supplier_name,
                "title": title,
                "startDate": start_date,
                "endDate": end_date,
                "currency": currency,
                "terms": terms,
            }
        )
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if supplier_region_id is not UNSET:
            field_dict["supplierRegionId"] = supplier_region_id
        if supplier_contact_email is not UNSET:
            field_dict["supplierContactEmail"] = supplier_contact_email
        if status is not UNSET:
            field_dict["status"] = status
        if total_cap_amount is not UNSET:
            field_dict["totalCapAmount"] = total_cap_amount
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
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
        if source_import_id is not UNSET:
            field_dict["sourceImportId"] = source_import_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contract_resale_input import ContractResaleInput
        from ..models.contract_term_input import ContractTermInput
        from ..models.due_rule_input import DueRuleInput

        d = dict(src_dict)
        supplier_name = d.pop("supplierName")

        title = d.pop("title")

        start_date = d.pop("startDate")

        end_date = d.pop("endDate")

        currency = d.pop("currency")

        terms = []
        _terms = d.pop("terms")
        for terms_item_data in _terms:
            terms_item = ContractTermInput.from_dict(terms_item_data)

            terms.append(terms_item)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        supplier_region_id = d.pop("supplierRegionId", UNSET)

        supplier_contact_email = d.pop("supplierContactEmail", UNSET)

        _status = d.pop("status", UNSET)
        status: CreateContractInputStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_create_contract_input_status(_status)

        total_cap_amount = d.pop("totalCapAmount", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        _resale = d.pop("resale", UNSET)
        resale: ContractResaleInput | Unset
        if isinstance(_resale, Unset):
            resale = UNSET
        else:
            resale = ContractResaleInput.from_dict(_resale)

        default_payment_terms_days = d.pop("defaultPaymentTermsDays", UNSET)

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

        source_import_id = d.pop("sourceImportId", UNSET)

        create_contract_input = cls(
            supplier_name=supplier_name,
            title=title,
            start_date=start_date,
            end_date=end_date,
            currency=currency,
            terms=terms,
            supplier_connection_id=supplier_connection_id,
            supplier_region_id=supplier_region_id,
            supplier_contact_email=supplier_contact_email,
            status=status,
            total_cap_amount=total_cap_amount,
            tolerance_pct=tolerance_pct,
            resale=resale,
            default_payment_terms_days=default_payment_terms_days,
            payment_terms_rule=payment_terms_rule,
            notes=notes,
            require_supplier_acceptance=require_supplier_acceptance,
            require_supplier_acceptance_on_join=require_supplier_acceptance_on_join,
            source_import_id=source_import_id,
        )

        create_contract_input.additional_properties = d
        return create_contract_input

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
