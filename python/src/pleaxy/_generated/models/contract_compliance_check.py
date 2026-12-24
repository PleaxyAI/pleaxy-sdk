from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_compliance_check_status import (
    ContractComplianceCheckStatus,
    check_contract_compliance_check_status,
)
from ..models.contract_compliance_check_terms_acknowledgement import (
    ContractComplianceCheckTermsAcknowledgement,
    check_contract_compliance_check_terms_acknowledgement,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_compliance_result import ContractComplianceResult
    from ..models.server_message import ServerMessage


T = TypeVar("T", bound="ContractComplianceCheck")


@_attrs_define
class ContractComplianceCheck:
    """
    Attributes:
        id (str):
        contract_id (str | Unset):
        invoice_id (str | Unset):
        status (ContractComplianceCheckStatus | Unset):
        findings (list[str] | Unset):
        finding_messages (list[ServerMessage] | Unset):
        checked_at (str | Unset):
        contract_version (float | Unset):
        terms_acknowledgement (ContractComplianceCheckTermsAcknowledgement | Unset):
        history (list[ContractComplianceResult] | Unset):
    """

    id: str
    contract_id: str | Unset = UNSET
    invoice_id: str | Unset = UNSET
    status: ContractComplianceCheckStatus | Unset = UNSET
    findings: list[str] | Unset = UNSET
    finding_messages: list[ServerMessage] | Unset = UNSET
    checked_at: str | Unset = UNSET
    contract_version: float | Unset = UNSET
    terms_acknowledgement: ContractComplianceCheckTermsAcknowledgement | Unset = UNSET
    history: list[ContractComplianceResult] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        contract_id = self.contract_id

        invoice_id = self.invoice_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        findings: list[str] | Unset = UNSET
        if not isinstance(self.findings, Unset):
            findings = self.findings

        finding_messages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.finding_messages, Unset):
            finding_messages = []
            for finding_messages_item_data in self.finding_messages:
                finding_messages_item = finding_messages_item_data.to_dict()
                finding_messages.append(finding_messages_item)

        checked_at = self.checked_at

        contract_version = self.contract_version

        terms_acknowledgement: str | Unset = UNSET
        if not isinstance(self.terms_acknowledgement, Unset):
            terms_acknowledgement = self.terms_acknowledgement

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if status is not UNSET:
            field_dict["status"] = status
        if findings is not UNSET:
            field_dict["findings"] = findings
        if finding_messages is not UNSET:
            field_dict["findingMessages"] = finding_messages
        if checked_at is not UNSET:
            field_dict["checkedAt"] = checked_at
        if contract_version is not UNSET:
            field_dict["contractVersion"] = contract_version
        if terms_acknowledgement is not UNSET:
            field_dict["termsAcknowledgement"] = terms_acknowledgement
        if history is not UNSET:
            field_dict["history"] = history

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contract_compliance_result import ContractComplianceResult
        from ..models.server_message import ServerMessage

        d = dict(src_dict)
        id = d.pop("id")

        contract_id = d.pop("contractId", UNSET)

        invoice_id = d.pop("invoiceId", UNSET)

        _status = d.pop("status", UNSET)
        status: ContractComplianceCheckStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_compliance_check_status(_status)

        findings = cast(list[str], d.pop("findings", UNSET))

        _finding_messages = d.pop("findingMessages", UNSET)
        finding_messages: list[ServerMessage] | Unset = UNSET
        if _finding_messages is not UNSET:
            finding_messages = []
            for finding_messages_item_data in _finding_messages:
                finding_messages_item = ServerMessage.from_dict(
                    finding_messages_item_data
                )

                finding_messages.append(finding_messages_item)

        checked_at = d.pop("checkedAt", UNSET)

        contract_version = d.pop("contractVersion", UNSET)

        _terms_acknowledgement = d.pop("termsAcknowledgement", UNSET)
        terms_acknowledgement: ContractComplianceCheckTermsAcknowledgement | Unset
        if isinstance(_terms_acknowledgement, Unset):
            terms_acknowledgement = UNSET
        else:
            terms_acknowledgement = (
                check_contract_compliance_check_terms_acknowledgement(
                    _terms_acknowledgement
                )
            )

        _history = d.pop("history", UNSET)
        history: list[ContractComplianceResult] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = ContractComplianceResult.from_dict(history_item_data)

                history.append(history_item)

        contract_compliance_check = cls(
            id=id,
            contract_id=contract_id,
            invoice_id=invoice_id,
            status=status,
            findings=findings,
            finding_messages=finding_messages,
            checked_at=checked_at,
            contract_version=contract_version,
            terms_acknowledgement=terms_acknowledgement,
            history=history,
        )

        contract_compliance_check.additional_properties = d
        return contract_compliance_check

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
