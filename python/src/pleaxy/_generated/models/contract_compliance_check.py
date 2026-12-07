from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        contract_id (Union[Unset, str]):
        invoice_id (Union[Unset, str]):
        status (Union[Unset, ContractComplianceCheckStatus]):
        findings (Union[Unset, List[str]]):
        finding_messages (Union[Unset, List['ServerMessage']]):
        checked_at (Union[Unset, str]):
        contract_version (Union[Unset, float]):
        terms_acknowledgement (Union[Unset, ContractComplianceCheckTermsAcknowledgement]):
        history (Union[Unset, List['ContractComplianceResult']]):
    """

    id: str
    contract_id: Union[Unset, str] = UNSET
    invoice_id: Union[Unset, str] = UNSET
    status: Union[Unset, ContractComplianceCheckStatus] = UNSET
    findings: Union[Unset, List[str]] = UNSET
    finding_messages: Union[Unset, List["ServerMessage"]] = UNSET
    checked_at: Union[Unset, str] = UNSET
    contract_version: Union[Unset, float] = UNSET
    terms_acknowledgement: Union[Unset, ContractComplianceCheckTermsAcknowledgement] = (
        UNSET
    )
    history: Union[Unset, List["ContractComplianceResult"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        contract_id = self.contract_id

        invoice_id = self.invoice_id

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        findings: Union[Unset, List[str]] = UNSET
        if not isinstance(self.findings, Unset):
            findings = self.findings

        finding_messages: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.finding_messages, Unset):
            finding_messages = []
            for finding_messages_item_data in self.finding_messages:
                finding_messages_item = finding_messages_item_data.to_dict()
                finding_messages.append(finding_messages_item)

        checked_at = self.checked_at

        contract_version = self.contract_version

        terms_acknowledgement: Union[Unset, str] = UNSET
        if not isinstance(self.terms_acknowledgement, Unset):
            terms_acknowledgement = self.terms_acknowledgement

        history: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.contract_compliance_result import ContractComplianceResult
        from ..models.server_message import ServerMessage

        d = src_dict.copy()
        id = d.pop("id")

        contract_id = d.pop("contractId", UNSET)

        invoice_id = d.pop("invoiceId", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, ContractComplianceCheckStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_compliance_check_status(_status)

        findings = cast(List[str], d.pop("findings", UNSET))

        finding_messages = []
        _finding_messages = d.pop("findingMessages", UNSET)
        for finding_messages_item_data in _finding_messages or []:
            finding_messages_item = ServerMessage.from_dict(finding_messages_item_data)

            finding_messages.append(finding_messages_item)

        checked_at = d.pop("checkedAt", UNSET)

        contract_version = d.pop("contractVersion", UNSET)

        _terms_acknowledgement = d.pop("termsAcknowledgement", UNSET)
        terms_acknowledgement: Union[Unset, ContractComplianceCheckTermsAcknowledgement]
        if isinstance(_terms_acknowledgement, Unset):
            terms_acknowledgement = UNSET
        else:
            terms_acknowledgement = (
                check_contract_compliance_check_terms_acknowledgement(
                    _terms_acknowledgement
                )
            )

        history = []
        _history = d.pop("history", UNSET)
        for history_item_data in _history or []:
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
