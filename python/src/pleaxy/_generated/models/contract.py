from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_status import ContractStatus, check_contract_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_clause import ContractClause
    from ..models.contract_clauses_reread import ContractClausesReread
    from ..models.contract_document import ContractDocument
    from ..models.contract_milestone_confirmations import ContractMilestoneConfirmations
    from ..models.contract_payment_terms_rule_type_0 import (
        ContractPaymentTermsRuleType0,
    )
    from ..models.contract_payment_terms_rule_type_1 import (
        ContractPaymentTermsRuleType1,
    )
    from ..models.contract_resale import ContractResale
    from ..models.contract_source_quote import ContractSourceQuote
    from ..models.contract_term import ContractTerm
    from ..models.contract_version_acknowledgement import ContractVersionAcknowledgement
    from ..models.purchase_order_supplier_invite import PurchaseOrderSupplierInvite


T = TypeVar("T", bound="Contract")


@_attrs_define
class Contract:
    """
    Attributes:
        id (str):
        buyer_org_id (str | Unset):
        buyer_name (str | Unset):
        supplier_org_id (str | Unset):
        supplier_name (str | Unset):
        buyer_region_name (str | Unset):
        supplier_region_name (str | Unset):
        title (str | Unset):
        status (ContractStatus | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        currency (str | Unset):
        total_cap_amount (float | Unset):
        tolerance_pct (float | Unset):
        terms (list[ContractTerm] | Unset):
        default_payment_terms_days (float | Unset):
        payment_terms_rule (ContractPaymentTermsRuleType0 | ContractPaymentTermsRuleType1 | Unset):
        resale (ContractResale | Unset):
        notes (str | Unset):
        supplier_contact_email (str | Unset):
        supplier_invite (PurchaseOrderSupplierInvite | Unset):
        supplier_connection_id (str | Unset):
        created_at (str | Unset):
        version (float | Unset):
        documents (list[ContractDocument] | Unset):
        clauses (list[ContractClause] | Unset):
        clauses_rev (float | Unset):
        milestone_confirmations (ContractMilestoneConfirmations | Unset):
        clauses_reread (ContractClausesReread | Unset):
        acknowledgement (ContractVersionAcknowledgement | Unset):
        require_supplier_acceptance (bool | Unset):
        require_supplier_acceptance_on_join (bool | Unset):
        accepted_version (float | Unset):
        source_event_id (str | Unset):
        source_quote (ContractSourceQuote | Unset):
    """

    id: str
    buyer_org_id: str | Unset = UNSET
    buyer_name: str | Unset = UNSET
    supplier_org_id: str | Unset = UNSET
    supplier_name: str | Unset = UNSET
    buyer_region_name: str | Unset = UNSET
    supplier_region_name: str | Unset = UNSET
    title: str | Unset = UNSET
    status: ContractStatus | Unset = UNSET
    start_date: str | Unset = UNSET
    end_date: str | Unset = UNSET
    currency: str | Unset = UNSET
    total_cap_amount: float | Unset = UNSET
    tolerance_pct: float | Unset = UNSET
    terms: list[ContractTerm] | Unset = UNSET
    default_payment_terms_days: float | Unset = UNSET
    payment_terms_rule: (
        ContractPaymentTermsRuleType0 | ContractPaymentTermsRuleType1 | Unset
    ) = UNSET
    resale: ContractResale | Unset = UNSET
    notes: str | Unset = UNSET
    supplier_contact_email: str | Unset = UNSET
    supplier_invite: PurchaseOrderSupplierInvite | Unset = UNSET
    supplier_connection_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    version: float | Unset = UNSET
    documents: list[ContractDocument] | Unset = UNSET
    clauses: list[ContractClause] | Unset = UNSET
    clauses_rev: float | Unset = UNSET
    milestone_confirmations: ContractMilestoneConfirmations | Unset = UNSET
    clauses_reread: ContractClausesReread | Unset = UNSET
    acknowledgement: ContractVersionAcknowledgement | Unset = UNSET
    require_supplier_acceptance: bool | Unset = UNSET
    require_supplier_acceptance_on_join: bool | Unset = UNSET
    accepted_version: float | Unset = UNSET
    source_event_id: str | Unset = UNSET
    source_quote: ContractSourceQuote | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_payment_terms_rule_type_0 import (
            ContractPaymentTermsRuleType0,
        )

        id = self.id

        buyer_org_id = self.buyer_org_id

        buyer_name = self.buyer_name

        supplier_org_id = self.supplier_org_id

        supplier_name = self.supplier_name

        buyer_region_name = self.buyer_region_name

        supplier_region_name = self.supplier_region_name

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

        default_payment_terms_days = self.default_payment_terms_days

        payment_terms_rule: dict[str, Any] | Unset
        if isinstance(self.payment_terms_rule, Unset):
            payment_terms_rule = UNSET
        elif isinstance(self.payment_terms_rule, ContractPaymentTermsRuleType0):
            payment_terms_rule = self.payment_terms_rule.to_dict()
        else:
            payment_terms_rule = self.payment_terms_rule.to_dict()

        resale: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resale, Unset):
            resale = self.resale.to_dict()

        notes = self.notes

        supplier_contact_email = self.supplier_contact_email

        supplier_invite: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier_invite, Unset):
            supplier_invite = self.supplier_invite.to_dict()

        supplier_connection_id = self.supplier_connection_id

        created_at = self.created_at

        version = self.version

        documents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.documents, Unset):
            documents = []
            for documents_item_data in self.documents:
                documents_item = documents_item_data.to_dict()
                documents.append(documents_item)

        clauses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.clauses, Unset):
            clauses = []
            for clauses_item_data in self.clauses:
                clauses_item = clauses_item_data.to_dict()
                clauses.append(clauses_item)

        clauses_rev = self.clauses_rev

        milestone_confirmations: dict[str, Any] | Unset = UNSET
        if not isinstance(self.milestone_confirmations, Unset):
            milestone_confirmations = self.milestone_confirmations.to_dict()

        clauses_reread: dict[str, Any] | Unset = UNSET
        if not isinstance(self.clauses_reread, Unset):
            clauses_reread = self.clauses_reread.to_dict()

        acknowledgement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acknowledgement, Unset):
            acknowledgement = self.acknowledgement.to_dict()

        require_supplier_acceptance = self.require_supplier_acceptance

        require_supplier_acceptance_on_join = self.require_supplier_acceptance_on_join

        accepted_version = self.accepted_version

        source_event_id = self.source_event_id

        source_quote: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_quote, Unset):
            source_quote = self.source_quote.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if buyer_org_id is not UNSET:
            field_dict["buyerOrgId"] = buyer_org_id
        if buyer_name is not UNSET:
            field_dict["buyerName"] = buyer_name
        if supplier_org_id is not UNSET:
            field_dict["supplierOrgId"] = supplier_org_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if buyer_region_name is not UNSET:
            field_dict["buyerRegionName"] = buyer_region_name
        if supplier_region_name is not UNSET:
            field_dict["supplierRegionName"] = supplier_region_name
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
        if default_payment_terms_days is not UNSET:
            field_dict["defaultPaymentTermsDays"] = default_payment_terms_days
        if payment_terms_rule is not UNSET:
            field_dict["paymentTermsRule"] = payment_terms_rule
        if resale is not UNSET:
            field_dict["resale"] = resale
        if notes is not UNSET:
            field_dict["notes"] = notes
        if supplier_contact_email is not UNSET:
            field_dict["supplierContactEmail"] = supplier_contact_email
        if supplier_invite is not UNSET:
            field_dict["supplierInvite"] = supplier_invite
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if version is not UNSET:
            field_dict["version"] = version
        if documents is not UNSET:
            field_dict["documents"] = documents
        if clauses is not UNSET:
            field_dict["clauses"] = clauses
        if clauses_rev is not UNSET:
            field_dict["clausesRev"] = clauses_rev
        if milestone_confirmations is not UNSET:
            field_dict["milestoneConfirmations"] = milestone_confirmations
        if clauses_reread is not UNSET:
            field_dict["clausesReread"] = clauses_reread
        if acknowledgement is not UNSET:
            field_dict["acknowledgement"] = acknowledgement
        if require_supplier_acceptance is not UNSET:
            field_dict["requireSupplierAcceptance"] = require_supplier_acceptance
        if require_supplier_acceptance_on_join is not UNSET:
            field_dict["requireSupplierAcceptanceOnJoin"] = (
                require_supplier_acceptance_on_join
            )
        if accepted_version is not UNSET:
            field_dict["acceptedVersion"] = accepted_version
        if source_event_id is not UNSET:
            field_dict["sourceEventId"] = source_event_id
        if source_quote is not UNSET:
            field_dict["sourceQuote"] = source_quote

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contract_clause import ContractClause
        from ..models.contract_clauses_reread import ContractClausesReread
        from ..models.contract_document import ContractDocument
        from ..models.contract_milestone_confirmations import (
            ContractMilestoneConfirmations,
        )
        from ..models.contract_payment_terms_rule_type_0 import (
            ContractPaymentTermsRuleType0,
        )
        from ..models.contract_payment_terms_rule_type_1 import (
            ContractPaymentTermsRuleType1,
        )
        from ..models.contract_resale import ContractResale
        from ..models.contract_source_quote import ContractSourceQuote
        from ..models.contract_term import ContractTerm
        from ..models.contract_version_acknowledgement import (
            ContractVersionAcknowledgement,
        )
        from ..models.purchase_order_supplier_invite import PurchaseOrderSupplierInvite

        d = dict(src_dict)
        id = d.pop("id")

        buyer_org_id = d.pop("buyerOrgId", UNSET)

        buyer_name = d.pop("buyerName", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        buyer_region_name = d.pop("buyerRegionName", UNSET)

        supplier_region_name = d.pop("supplierRegionName", UNSET)

        title = d.pop("title", UNSET)

        _status = d.pop("status", UNSET)
        status: ContractStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_status(_status)

        start_date = d.pop("startDate", UNSET)

        end_date = d.pop("endDate", UNSET)

        currency = d.pop("currency", UNSET)

        total_cap_amount = d.pop("totalCapAmount", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        _terms = d.pop("terms", UNSET)
        terms: list[ContractTerm] | Unset = UNSET
        if _terms is not UNSET:
            terms = []
            for terms_item_data in _terms:
                terms_item = ContractTerm.from_dict(terms_item_data)

                terms.append(terms_item)

        default_payment_terms_days = d.pop("defaultPaymentTermsDays", UNSET)

        def _parse_payment_terms_rule(
            data: object,
        ) -> ContractPaymentTermsRuleType0 | ContractPaymentTermsRuleType1 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_terms_rule_type_0 = ContractPaymentTermsRuleType0.from_dict(
                    data
                )

                return payment_terms_rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            payment_terms_rule_type_1 = ContractPaymentTermsRuleType1.from_dict(data)

            return payment_terms_rule_type_1

        payment_terms_rule = _parse_payment_terms_rule(d.pop("paymentTermsRule", UNSET))

        _resale = d.pop("resale", UNSET)
        resale: ContractResale | Unset
        if isinstance(_resale, Unset):
            resale = UNSET
        else:
            resale = ContractResale.from_dict(_resale)

        notes = d.pop("notes", UNSET)

        supplier_contact_email = d.pop("supplierContactEmail", UNSET)

        _supplier_invite = d.pop("supplierInvite", UNSET)
        supplier_invite: PurchaseOrderSupplierInvite | Unset
        if isinstance(_supplier_invite, Unset):
            supplier_invite = UNSET
        else:
            supplier_invite = PurchaseOrderSupplierInvite.from_dict(_supplier_invite)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        created_at = d.pop("createdAt", UNSET)

        version = d.pop("version", UNSET)

        _documents = d.pop("documents", UNSET)
        documents: list[ContractDocument] | Unset = UNSET
        if _documents is not UNSET:
            documents = []
            for documents_item_data in _documents:
                documents_item = ContractDocument.from_dict(documents_item_data)

                documents.append(documents_item)

        _clauses = d.pop("clauses", UNSET)
        clauses: list[ContractClause] | Unset = UNSET
        if _clauses is not UNSET:
            clauses = []
            for clauses_item_data in _clauses:
                clauses_item = ContractClause.from_dict(clauses_item_data)

                clauses.append(clauses_item)

        clauses_rev = d.pop("clausesRev", UNSET)

        _milestone_confirmations = d.pop("milestoneConfirmations", UNSET)
        milestone_confirmations: ContractMilestoneConfirmations | Unset
        if isinstance(_milestone_confirmations, Unset):
            milestone_confirmations = UNSET
        else:
            milestone_confirmations = ContractMilestoneConfirmations.from_dict(
                _milestone_confirmations
            )

        _clauses_reread = d.pop("clausesReread", UNSET)
        clauses_reread: ContractClausesReread | Unset
        if isinstance(_clauses_reread, Unset):
            clauses_reread = UNSET
        else:
            clauses_reread = ContractClausesReread.from_dict(_clauses_reread)

        _acknowledgement = d.pop("acknowledgement", UNSET)
        acknowledgement: ContractVersionAcknowledgement | Unset
        if isinstance(_acknowledgement, Unset):
            acknowledgement = UNSET
        else:
            acknowledgement = ContractVersionAcknowledgement.from_dict(_acknowledgement)

        require_supplier_acceptance = d.pop("requireSupplierAcceptance", UNSET)

        require_supplier_acceptance_on_join = d.pop(
            "requireSupplierAcceptanceOnJoin", UNSET
        )

        accepted_version = d.pop("acceptedVersion", UNSET)

        source_event_id = d.pop("sourceEventId", UNSET)

        _source_quote = d.pop("sourceQuote", UNSET)
        source_quote: ContractSourceQuote | Unset
        if isinstance(_source_quote, Unset):
            source_quote = UNSET
        else:
            source_quote = ContractSourceQuote.from_dict(_source_quote)

        contract = cls(
            id=id,
            buyer_org_id=buyer_org_id,
            buyer_name=buyer_name,
            supplier_org_id=supplier_org_id,
            supplier_name=supplier_name,
            buyer_region_name=buyer_region_name,
            supplier_region_name=supplier_region_name,
            title=title,
            status=status,
            start_date=start_date,
            end_date=end_date,
            currency=currency,
            total_cap_amount=total_cap_amount,
            tolerance_pct=tolerance_pct,
            terms=terms,
            default_payment_terms_days=default_payment_terms_days,
            payment_terms_rule=payment_terms_rule,
            resale=resale,
            notes=notes,
            supplier_contact_email=supplier_contact_email,
            supplier_invite=supplier_invite,
            supplier_connection_id=supplier_connection_id,
            created_at=created_at,
            version=version,
            documents=documents,
            clauses=clauses,
            clauses_rev=clauses_rev,
            milestone_confirmations=milestone_confirmations,
            clauses_reread=clauses_reread,
            acknowledgement=acknowledgement,
            require_supplier_acceptance=require_supplier_acceptance,
            require_supplier_acceptance_on_join=require_supplier_acceptance_on_join,
            accepted_version=accepted_version,
            source_event_id=source_event_id,
            source_quote=source_quote,
        )

        contract.additional_properties = d
        return contract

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
