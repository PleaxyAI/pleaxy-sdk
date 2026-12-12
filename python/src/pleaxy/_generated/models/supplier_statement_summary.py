from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_statement_summary_closing_balance_source import (
    SupplierStatementSummaryClosingBalanceSource,
    check_supplier_statement_summary_closing_balance_source,
)
from ..models.supplier_statement_summary_status import (
    SupplierStatementSummaryStatus,
    check_supplier_statement_summary_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_message import StatementMessage
    from ..models.supplier_statement_summary_document import (
        SupplierStatementSummaryDocument,
    )
    from ..models.supplier_statement_summary_error_params import (
        SupplierStatementSummaryErrorParams,
    )
    from ..models.supplier_statement_summary_stated import (
        SupplierStatementSummaryStated,
    )
    from ..models.supplier_statement_summary_summary import (
        SupplierStatementSummarySummary,
    )


T = TypeVar("T", bound="SupplierStatementSummary")


@_attrs_define
class SupplierStatementSummary:
    """
    Attributes:
        id (str):
        error (Union[Unset, str]):
        supplier_org_id (Union[Unset, str]):
        supplier_name (Union[Unset, str]):
        status (Union[Unset, SupplierStatementSummaryStatus]):
        created_at (Union[Unset, str]):
        supplier_connection_id (Union[Unset, str]):
        currency (Union[Unset, str]):
        file_name (Union[Unset, str]):
        stated (Union[Unset, SupplierStatementSummaryStated]):
        created_by (Union[Unset, str]):
        created_by_name (Union[Unset, str]):
        statement_date (Union[Unset, str]):
        closing_balance (Union[Unset, float]):
        closing_balance_source (Union[Unset, SupplierStatementSummaryClosingBalanceSource]):
        running_balance (Union[Unset, bool]):
        summary (Union[Unset, SupplierStatementSummarySummary]):
        checked_at (Union[Unset, str]):
        document (Union[Unset, SupplierStatementSummaryDocument]):
        started_at (Union[Unset, str]):
        finished_at (Union[Unset, str]):
        error_message_id (Union[Unset, str]):
        error_params (Union[Unset, SupplierStatementSummaryErrorParams]):
        messages (Union[Unset, List['StatementMessage']]):
        documents_requested_at (Union[Unset, str]):
        payment_details_sent_at (Union[Unset, str]):
    """

    id: str
    error: Union[Unset, str] = UNSET
    supplier_org_id: Union[Unset, str] = UNSET
    supplier_name: Union[Unset, str] = UNSET
    status: Union[Unset, SupplierStatementSummaryStatus] = UNSET
    created_at: Union[Unset, str] = UNSET
    supplier_connection_id: Union[Unset, str] = UNSET
    currency: Union[Unset, str] = UNSET
    file_name: Union[Unset, str] = UNSET
    stated: Union[Unset, "SupplierStatementSummaryStated"] = UNSET
    created_by: Union[Unset, str] = UNSET
    created_by_name: Union[Unset, str] = UNSET
    statement_date: Union[Unset, str] = UNSET
    closing_balance: Union[Unset, float] = UNSET
    closing_balance_source: Union[
        Unset, SupplierStatementSummaryClosingBalanceSource
    ] = UNSET
    running_balance: Union[Unset, bool] = UNSET
    summary: Union[Unset, "SupplierStatementSummarySummary"] = UNSET
    checked_at: Union[Unset, str] = UNSET
    document: Union[Unset, "SupplierStatementSummaryDocument"] = UNSET
    started_at: Union[Unset, str] = UNSET
    finished_at: Union[Unset, str] = UNSET
    error_message_id: Union[Unset, str] = UNSET
    error_params: Union[Unset, "SupplierStatementSummaryErrorParams"] = UNSET
    messages: Union[Unset, List["StatementMessage"]] = UNSET
    documents_requested_at: Union[Unset, str] = UNSET
    payment_details_sent_at: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        error = self.error

        supplier_org_id = self.supplier_org_id

        supplier_name = self.supplier_name

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        created_at = self.created_at

        supplier_connection_id = self.supplier_connection_id

        currency = self.currency

        file_name = self.file_name

        stated: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.stated, Unset):
            stated = self.stated.to_dict()

        created_by = self.created_by

        created_by_name = self.created_by_name

        statement_date = self.statement_date

        closing_balance = self.closing_balance

        closing_balance_source: Union[Unset, str] = UNSET
        if not isinstance(self.closing_balance_source, Unset):
            closing_balance_source = self.closing_balance_source

        running_balance = self.running_balance

        summary: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        checked_at = self.checked_at

        document: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        started_at = self.started_at

        finished_at = self.finished_at

        error_message_id = self.error_message_id

        error_params: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.error_params, Unset):
            error_params = self.error_params.to_dict()

        messages: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.messages, Unset):
            messages = []
            for messages_item_data in self.messages:
                messages_item = messages_item_data.to_dict()
                messages.append(messages_item)

        documents_requested_at = self.documents_requested_at

        payment_details_sent_at = self.payment_details_sent_at

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if error is not UNSET:
            field_dict["error"] = error
        if supplier_org_id is not UNSET:
            field_dict["supplierOrgId"] = supplier_org_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if stated is not UNSET:
            field_dict["stated"] = stated
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if statement_date is not UNSET:
            field_dict["statementDate"] = statement_date
        if closing_balance is not UNSET:
            field_dict["closingBalance"] = closing_balance
        if closing_balance_source is not UNSET:
            field_dict["closingBalanceSource"] = closing_balance_source
        if running_balance is not UNSET:
            field_dict["runningBalance"] = running_balance
        if summary is not UNSET:
            field_dict["summary"] = summary
        if checked_at is not UNSET:
            field_dict["checkedAt"] = checked_at
        if document is not UNSET:
            field_dict["document"] = document
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if error_message_id is not UNSET:
            field_dict["errorMessageId"] = error_message_id
        if error_params is not UNSET:
            field_dict["errorParams"] = error_params
        if messages is not UNSET:
            field_dict["messages"] = messages
        if documents_requested_at is not UNSET:
            field_dict["documentsRequestedAt"] = documents_requested_at
        if payment_details_sent_at is not UNSET:
            field_dict["paymentDetailsSentAt"] = payment_details_sent_at

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.statement_message import StatementMessage
        from ..models.supplier_statement_summary_document import (
            SupplierStatementSummaryDocument,
        )
        from ..models.supplier_statement_summary_error_params import (
            SupplierStatementSummaryErrorParams,
        )
        from ..models.supplier_statement_summary_stated import (
            SupplierStatementSummaryStated,
        )
        from ..models.supplier_statement_summary_summary import (
            SupplierStatementSummarySummary,
        )

        d = src_dict.copy()
        id = d.pop("id")

        error = d.pop("error", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, SupplierStatementSummaryStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_statement_summary_status(_status)

        created_at = d.pop("createdAt", UNSET)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        currency = d.pop("currency", UNSET)

        file_name = d.pop("fileName", UNSET)

        _stated = d.pop("stated", UNSET)
        stated: Union[Unset, SupplierStatementSummaryStated]
        if isinstance(_stated, Unset):
            stated = UNSET
        else:
            stated = SupplierStatementSummaryStated.from_dict(_stated)

        created_by = d.pop("createdBy", UNSET)

        created_by_name = d.pop("createdByName", UNSET)

        statement_date = d.pop("statementDate", UNSET)

        closing_balance = d.pop("closingBalance", UNSET)

        _closing_balance_source = d.pop("closingBalanceSource", UNSET)
        closing_balance_source: Union[
            Unset, SupplierStatementSummaryClosingBalanceSource
        ]
        if isinstance(_closing_balance_source, Unset):
            closing_balance_source = UNSET
        else:
            closing_balance_source = (
                check_supplier_statement_summary_closing_balance_source(
                    _closing_balance_source
                )
            )

        running_balance = d.pop("runningBalance", UNSET)

        _summary = d.pop("summary", UNSET)
        summary: Union[Unset, SupplierStatementSummarySummary]
        if isinstance(_summary, Unset):
            summary = UNSET
        else:
            summary = SupplierStatementSummarySummary.from_dict(_summary)

        checked_at = d.pop("checkedAt", UNSET)

        _document = d.pop("document", UNSET)
        document: Union[Unset, SupplierStatementSummaryDocument]
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = SupplierStatementSummaryDocument.from_dict(_document)

        started_at = d.pop("startedAt", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        error_message_id = d.pop("errorMessageId", UNSET)

        _error_params = d.pop("errorParams", UNSET)
        error_params: Union[Unset, SupplierStatementSummaryErrorParams]
        if isinstance(_error_params, Unset):
            error_params = UNSET
        else:
            error_params = SupplierStatementSummaryErrorParams.from_dict(_error_params)

        messages = []
        _messages = d.pop("messages", UNSET)
        for messages_item_data in _messages or []:
            messages_item = StatementMessage.from_dict(messages_item_data)

            messages.append(messages_item)

        documents_requested_at = d.pop("documentsRequestedAt", UNSET)

        payment_details_sent_at = d.pop("paymentDetailsSentAt", UNSET)

        supplier_statement_summary = cls(
            id=id,
            error=error,
            supplier_org_id=supplier_org_id,
            supplier_name=supplier_name,
            status=status,
            created_at=created_at,
            supplier_connection_id=supplier_connection_id,
            currency=currency,
            file_name=file_name,
            stated=stated,
            created_by=created_by,
            created_by_name=created_by_name,
            statement_date=statement_date,
            closing_balance=closing_balance,
            closing_balance_source=closing_balance_source,
            running_balance=running_balance,
            summary=summary,
            checked_at=checked_at,
            document=document,
            started_at=started_at,
            finished_at=finished_at,
            error_message_id=error_message_id,
            error_params=error_params,
            messages=messages,
            documents_requested_at=documents_requested_at,
            payment_details_sent_at=payment_details_sent_at,
        )

        supplier_statement_summary.additional_properties = d
        return supplier_statement_summary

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
