from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_credit_requests_result_credit_requests_item_outcome import (
    ListCreditRequestsResultCreditRequestsItemOutcome,
    check_list_credit_requests_result_credit_requests_item_outcome,
)
from ..models.list_credit_requests_result_credit_requests_item_source import (
    ListCreditRequestsResultCreditRequestsItemSource,
    check_list_credit_requests_result_credit_requests_item_source,
)
from ..models.list_credit_requests_result_credit_requests_item_status import (
    ListCreditRequestsResultCreditRequestsItemStatus,
    check_list_credit_requests_result_credit_requests_item_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_audit_clause import BillingAuditClause
    from ..models.billing_audit_finding import BillingAuditFinding
    from ..models.credit_request_answer import CreditRequestAnswer
    from ..models.credit_request_credit_note import CreditRequestCreditNote
    from ..models.credit_request_delivery import CreditRequestDelivery
    from ..models.credit_request_follow_up import CreditRequestFollowUp
    from ..models.credit_request_history_entry import CreditRequestHistoryEntry
    from ..models.credit_request_protest import CreditRequestProtest
    from ..models.credit_request_reply import CreditRequestReply
    from ..models.list_credit_requests_result_credit_requests_item_audit_period import (
        ListCreditRequestsResultCreditRequestsItemAuditPeriod,
    )


T = TypeVar("T", bound="ListCreditRequestsResultCreditRequestsItem")


@_attrs_define
class ListCreditRequestsResultCreditRequestsItem:
    """
    Attributes:
        id (str):
        finding_keys (Union[Unset, List[str]]):
        supplier (Union[Unset, str]):
        status (Union[Unset, ListCreditRequestsResultCreditRequestsItemStatus]):
        created_at (Union[Unset, str]):
        amount (Union[Unset, float]):
        answer (Union[Unset, CreditRequestAnswer]):
        updated_at (Union[Unset, str]):
        currency (Union[Unset, str]):
        invoice_id (Union[Unset, str]):
        version (Union[Unset, float]):
        source (Union[Unset, ListCreditRequestsResultCreditRequestsItemSource]):
        outcome (Union[Unset, ListCreditRequestsResultCreditRequestsItemOutcome]):
        tax (Union[Unset, float]):
        history (Union[Unset, List['CreditRequestHistoryEntry']]):
        findings (Union[Unset, List['BillingAuditFinding']]):
        clauses (Union[Unset, List['BillingAuditClause']]):
        created_by (Union[Unset, str]):
        created_by_name (Union[Unset, str]):
        report_id (Union[Unset, str]):
        audit_period (Union[Unset, ListCreditRequestsResultCreditRequestsItemAuditPeriod]):
        decline_reason (Union[Unset, str]):
        requested_on (Union[Unset, str]):
        credit_notes (Union[Unset, List['CreditRequestCreditNote']]):
        credited (Union[Unset, float]):
        delivery (Union[Unset, CreditRequestDelivery]):
        follow_up (Union[Unset, CreditRequestFollowUp]):
        protest (Union[Unset, CreditRequestProtest]):
        replies (Union[Unset, List['CreditRequestReply']]):
    """

    id: str
    finding_keys: Union[Unset, List[str]] = UNSET
    supplier: Union[Unset, str] = UNSET
    status: Union[Unset, ListCreditRequestsResultCreditRequestsItemStatus] = UNSET
    created_at: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    answer: Union[Unset, "CreditRequestAnswer"] = UNSET
    updated_at: Union[Unset, str] = UNSET
    currency: Union[Unset, str] = UNSET
    invoice_id: Union[Unset, str] = UNSET
    version: Union[Unset, float] = UNSET
    source: Union[Unset, ListCreditRequestsResultCreditRequestsItemSource] = UNSET
    outcome: Union[Unset, ListCreditRequestsResultCreditRequestsItemOutcome] = UNSET
    tax: Union[Unset, float] = UNSET
    history: Union[Unset, List["CreditRequestHistoryEntry"]] = UNSET
    findings: Union[Unset, List["BillingAuditFinding"]] = UNSET
    clauses: Union[Unset, List["BillingAuditClause"]] = UNSET
    created_by: Union[Unset, str] = UNSET
    created_by_name: Union[Unset, str] = UNSET
    report_id: Union[Unset, str] = UNSET
    audit_period: Union[
        Unset, "ListCreditRequestsResultCreditRequestsItemAuditPeriod"
    ] = UNSET
    decline_reason: Union[Unset, str] = UNSET
    requested_on: Union[Unset, str] = UNSET
    credit_notes: Union[Unset, List["CreditRequestCreditNote"]] = UNSET
    credited: Union[Unset, float] = UNSET
    delivery: Union[Unset, "CreditRequestDelivery"] = UNSET
    follow_up: Union[Unset, "CreditRequestFollowUp"] = UNSET
    protest: Union[Unset, "CreditRequestProtest"] = UNSET
    replies: Union[Unset, List["CreditRequestReply"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        finding_keys: Union[Unset, List[str]] = UNSET
        if not isinstance(self.finding_keys, Unset):
            finding_keys = self.finding_keys

        supplier = self.supplier

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        created_at = self.created_at

        amount = self.amount

        answer: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.answer, Unset):
            answer = self.answer.to_dict()

        updated_at = self.updated_at

        currency = self.currency

        invoice_id = self.invoice_id

        version = self.version

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        outcome: Union[Unset, str] = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        tax = self.tax

        history: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        findings: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.findings, Unset):
            findings = []
            for findings_item_data in self.findings:
                findings_item = findings_item_data.to_dict()
                findings.append(findings_item)

        clauses: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.clauses, Unset):
            clauses = []
            for clauses_item_data in self.clauses:
                clauses_item = clauses_item_data.to_dict()
                clauses.append(clauses_item)

        created_by = self.created_by

        created_by_name = self.created_by_name

        report_id = self.report_id

        audit_period: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.audit_period, Unset):
            audit_period = self.audit_period.to_dict()

        decline_reason = self.decline_reason

        requested_on = self.requested_on

        credit_notes: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.credit_notes, Unset):
            credit_notes = []
            for credit_notes_item_data in self.credit_notes:
                credit_notes_item = credit_notes_item_data.to_dict()
                credit_notes.append(credit_notes_item)

        credited = self.credited

        delivery: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.delivery, Unset):
            delivery = self.delivery.to_dict()

        follow_up: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.follow_up, Unset):
            follow_up = self.follow_up.to_dict()

        protest: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.protest, Unset):
            protest = self.protest.to_dict()

        replies: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.replies, Unset):
            replies = []
            for replies_item_data in self.replies:
                replies_item = replies_item_data.to_dict()
                replies.append(replies_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if finding_keys is not UNSET:
            field_dict["findingKeys"] = finding_keys
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if amount is not UNSET:
            field_dict["amount"] = amount
        if answer is not UNSET:
            field_dict["answer"] = answer
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if currency is not UNSET:
            field_dict["currency"] = currency
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if version is not UNSET:
            field_dict["version"] = version
        if source is not UNSET:
            field_dict["source"] = source
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if tax is not UNSET:
            field_dict["tax"] = tax
        if history is not UNSET:
            field_dict["history"] = history
        if findings is not UNSET:
            field_dict["findings"] = findings
        if clauses is not UNSET:
            field_dict["clauses"] = clauses
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if report_id is not UNSET:
            field_dict["reportId"] = report_id
        if audit_period is not UNSET:
            field_dict["auditPeriod"] = audit_period
        if decline_reason is not UNSET:
            field_dict["declineReason"] = decline_reason
        if requested_on is not UNSET:
            field_dict["requestedOn"] = requested_on
        if credit_notes is not UNSET:
            field_dict["creditNotes"] = credit_notes
        if credited is not UNSET:
            field_dict["credited"] = credited
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if follow_up is not UNSET:
            field_dict["followUp"] = follow_up
        if protest is not UNSET:
            field_dict["protest"] = protest
        if replies is not UNSET:
            field_dict["replies"] = replies

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.billing_audit_clause import BillingAuditClause
        from ..models.billing_audit_finding import BillingAuditFinding
        from ..models.credit_request_answer import CreditRequestAnswer
        from ..models.credit_request_credit_note import CreditRequestCreditNote
        from ..models.credit_request_delivery import CreditRequestDelivery
        from ..models.credit_request_follow_up import CreditRequestFollowUp
        from ..models.credit_request_history_entry import CreditRequestHistoryEntry
        from ..models.credit_request_protest import CreditRequestProtest
        from ..models.credit_request_reply import CreditRequestReply
        from ..models.list_credit_requests_result_credit_requests_item_audit_period import (
            ListCreditRequestsResultCreditRequestsItemAuditPeriod,
        )

        d = src_dict.copy()
        id = d.pop("id")

        finding_keys = cast(List[str], d.pop("findingKeys", UNSET))

        supplier = d.pop("supplier", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, ListCreditRequestsResultCreditRequestsItemStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_list_credit_requests_result_credit_requests_item_status(
                _status
            )

        created_at = d.pop("createdAt", UNSET)

        amount = d.pop("amount", UNSET)

        _answer = d.pop("answer", UNSET)
        answer: Union[Unset, CreditRequestAnswer]
        if isinstance(_answer, Unset):
            answer = UNSET
        else:
            answer = CreditRequestAnswer.from_dict(_answer)

        updated_at = d.pop("updatedAt", UNSET)

        currency = d.pop("currency", UNSET)

        invoice_id = d.pop("invoiceId", UNSET)

        version = d.pop("version", UNSET)

        _source = d.pop("source", UNSET)
        source: Union[Unset, ListCreditRequestsResultCreditRequestsItemSource]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_list_credit_requests_result_credit_requests_item_source(
                _source
            )

        _outcome = d.pop("outcome", UNSET)
        outcome: Union[Unset, ListCreditRequestsResultCreditRequestsItemOutcome]
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_list_credit_requests_result_credit_requests_item_outcome(
                _outcome
            )

        tax = d.pop("tax", UNSET)

        history = []
        _history = d.pop("history", UNSET)
        for history_item_data in _history or []:
            history_item = CreditRequestHistoryEntry.from_dict(history_item_data)

            history.append(history_item)

        findings = []
        _findings = d.pop("findings", UNSET)
        for findings_item_data in _findings or []:
            findings_item = BillingAuditFinding.from_dict(findings_item_data)

            findings.append(findings_item)

        clauses = []
        _clauses = d.pop("clauses", UNSET)
        for clauses_item_data in _clauses or []:
            clauses_item = BillingAuditClause.from_dict(clauses_item_data)

            clauses.append(clauses_item)

        created_by = d.pop("createdBy", UNSET)

        created_by_name = d.pop("createdByName", UNSET)

        report_id = d.pop("reportId", UNSET)

        _audit_period = d.pop("auditPeriod", UNSET)
        audit_period: Union[
            Unset, ListCreditRequestsResultCreditRequestsItemAuditPeriod
        ]
        if isinstance(_audit_period, Unset):
            audit_period = UNSET
        else:
            audit_period = (
                ListCreditRequestsResultCreditRequestsItemAuditPeriod.from_dict(
                    _audit_period
                )
            )

        decline_reason = d.pop("declineReason", UNSET)

        requested_on = d.pop("requestedOn", UNSET)

        credit_notes = []
        _credit_notes = d.pop("creditNotes", UNSET)
        for credit_notes_item_data in _credit_notes or []:
            credit_notes_item = CreditRequestCreditNote.from_dict(
                credit_notes_item_data
            )

            credit_notes.append(credit_notes_item)

        credited = d.pop("credited", UNSET)

        _delivery = d.pop("delivery", UNSET)
        delivery: Union[Unset, CreditRequestDelivery]
        if isinstance(_delivery, Unset):
            delivery = UNSET
        else:
            delivery = CreditRequestDelivery.from_dict(_delivery)

        _follow_up = d.pop("followUp", UNSET)
        follow_up: Union[Unset, CreditRequestFollowUp]
        if isinstance(_follow_up, Unset):
            follow_up = UNSET
        else:
            follow_up = CreditRequestFollowUp.from_dict(_follow_up)

        _protest = d.pop("protest", UNSET)
        protest: Union[Unset, CreditRequestProtest]
        if isinstance(_protest, Unset):
            protest = UNSET
        else:
            protest = CreditRequestProtest.from_dict(_protest)

        replies = []
        _replies = d.pop("replies", UNSET)
        for replies_item_data in _replies or []:
            replies_item = CreditRequestReply.from_dict(replies_item_data)

            replies.append(replies_item)

        list_credit_requests_result_credit_requests_item = cls(
            id=id,
            finding_keys=finding_keys,
            supplier=supplier,
            status=status,
            created_at=created_at,
            amount=amount,
            answer=answer,
            updated_at=updated_at,
            currency=currency,
            invoice_id=invoice_id,
            version=version,
            source=source,
            outcome=outcome,
            tax=tax,
            history=history,
            findings=findings,
            clauses=clauses,
            created_by=created_by,
            created_by_name=created_by_name,
            report_id=report_id,
            audit_period=audit_period,
            decline_reason=decline_reason,
            requested_on=requested_on,
            credit_notes=credit_notes,
            credited=credited,
            delivery=delivery,
            follow_up=follow_up,
            protest=protest,
            replies=replies,
        )

        list_credit_requests_result_credit_requests_item.additional_properties = d
        return list_credit_requests_result_credit_requests_item

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
