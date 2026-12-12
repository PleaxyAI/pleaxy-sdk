from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_statement_view_closing_balance_source import (
    SupplierStatementViewClosingBalanceSource,
    check_supplier_statement_view_closing_balance_source,
)
from ..models.supplier_statement_view_status import (
    SupplierStatementViewStatus,
    check_supplier_statement_view_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_line import StatementLine
    from ..models.statement_message import StatementMessage
    from ..models.statement_reach import StatementReach
    from ..models.statement_result_row import StatementResultRow
    from ..models.supplier_statement_view_columns import SupplierStatementViewColumns
    from ..models.supplier_statement_view_document import SupplierStatementViewDocument
    from ..models.supplier_statement_view_error_params import (
        SupplierStatementViewErrorParams,
    )
    from ..models.supplier_statement_view_skipped_item import (
        SupplierStatementViewSkippedItem,
    )
    from ..models.supplier_statement_view_stated import SupplierStatementViewStated
    from ..models.supplier_statement_view_summary import SupplierStatementViewSummary


T = TypeVar("T", bound="SupplierStatementView")


@_attrs_define
class SupplierStatementView:
    """
    Attributes:
        id (str):
        supplier_connection_id (Union[Unset, str]):
        supplier_name (Union[Unset, str]):
        supplier_org_id (Union[Unset, str]):
        file_name (Union[Unset, str]):
        statement_date (Union[Unset, str]):
        currency (Union[Unset, str]):
        closing_balance (Union[Unset, float]):
        closing_balance_source (Union[Unset, SupplierStatementViewClosingBalanceSource]):
        running_balance (Union[Unset, bool]):
        columns (Union[Unset, SupplierStatementViewColumns]):
        skipped (Union[Unset, List['SupplierStatementViewSkippedItem']]):
        lines (Union[Unset, List['StatementLine']]):
        summary (Union[Unset, SupplierStatementViewSummary]):
        checked_at (Union[Unset, str]):
        created_at (Union[Unset, str]):
        created_by (Union[Unset, str]):
        created_by_name (Union[Unset, str]):
        status (Union[Unset, SupplierStatementViewStatus]):
        document (Union[Unset, SupplierStatementViewDocument]):
        stated (Union[Unset, SupplierStatementViewStated]):
        started_at (Union[Unset, str]):
        finished_at (Union[Unset, str]):
        error (Union[Unset, str]):
        error_message_id (Union[Unset, str]):
        error_params (Union[Unset, SupplierStatementViewErrorParams]):
        messages (Union[Unset, List['StatementMessage']]):
        documents_requested_at (Union[Unset, str]):
        payment_details_sent_at (Union[Unset, str]):
        rows (Union[Unset, List['StatementResultRow']]):
        reach (Union[Unset, StatementReach]):
    """

    id: str
    supplier_connection_id: Union[Unset, str] = UNSET
    supplier_name: Union[Unset, str] = UNSET
    supplier_org_id: Union[Unset, str] = UNSET
    file_name: Union[Unset, str] = UNSET
    statement_date: Union[Unset, str] = UNSET
    currency: Union[Unset, str] = UNSET
    closing_balance: Union[Unset, float] = UNSET
    closing_balance_source: Union[Unset, SupplierStatementViewClosingBalanceSource] = (
        UNSET
    )
    running_balance: Union[Unset, bool] = UNSET
    columns: Union[Unset, "SupplierStatementViewColumns"] = UNSET
    skipped: Union[Unset, List["SupplierStatementViewSkippedItem"]] = UNSET
    lines: Union[Unset, List["StatementLine"]] = UNSET
    summary: Union[Unset, "SupplierStatementViewSummary"] = UNSET
    checked_at: Union[Unset, str] = UNSET
    created_at: Union[Unset, str] = UNSET
    created_by: Union[Unset, str] = UNSET
    created_by_name: Union[Unset, str] = UNSET
    status: Union[Unset, SupplierStatementViewStatus] = UNSET
    document: Union[Unset, "SupplierStatementViewDocument"] = UNSET
    stated: Union[Unset, "SupplierStatementViewStated"] = UNSET
    started_at: Union[Unset, str] = UNSET
    finished_at: Union[Unset, str] = UNSET
    error: Union[Unset, str] = UNSET
    error_message_id: Union[Unset, str] = UNSET
    error_params: Union[Unset, "SupplierStatementViewErrorParams"] = UNSET
    messages: Union[Unset, List["StatementMessage"]] = UNSET
    documents_requested_at: Union[Unset, str] = UNSET
    payment_details_sent_at: Union[Unset, str] = UNSET
    rows: Union[Unset, List["StatementResultRow"]] = UNSET
    reach: Union[Unset, "StatementReach"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        supplier_connection_id = self.supplier_connection_id

        supplier_name = self.supplier_name

        supplier_org_id = self.supplier_org_id

        file_name = self.file_name

        statement_date = self.statement_date

        currency = self.currency

        closing_balance = self.closing_balance

        closing_balance_source: Union[Unset, str] = UNSET
        if not isinstance(self.closing_balance_source, Unset):
            closing_balance_source = self.closing_balance_source

        running_balance = self.running_balance

        columns: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.columns, Unset):
            columns = self.columns.to_dict()

        skipped: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item = skipped_item_data.to_dict()
                skipped.append(skipped_item)

        lines: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        summary: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        checked_at = self.checked_at

        created_at = self.created_at

        created_by = self.created_by

        created_by_name = self.created_by_name

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        document: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        stated: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.stated, Unset):
            stated = self.stated.to_dict()

        started_at = self.started_at

        finished_at = self.finished_at

        error = self.error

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

        rows: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data.to_dict()
                rows.append(rows_item)

        reach: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.reach, Unset):
            reach = self.reach.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if supplier_org_id is not UNSET:
            field_dict["supplierOrgId"] = supplier_org_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if statement_date is not UNSET:
            field_dict["statementDate"] = statement_date
        if currency is not UNSET:
            field_dict["currency"] = currency
        if closing_balance is not UNSET:
            field_dict["closingBalance"] = closing_balance
        if closing_balance_source is not UNSET:
            field_dict["closingBalanceSource"] = closing_balance_source
        if running_balance is not UNSET:
            field_dict["runningBalance"] = running_balance
        if columns is not UNSET:
            field_dict["columns"] = columns
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if lines is not UNSET:
            field_dict["lines"] = lines
        if summary is not UNSET:
            field_dict["summary"] = summary
        if checked_at is not UNSET:
            field_dict["checkedAt"] = checked_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if status is not UNSET:
            field_dict["status"] = status
        if document is not UNSET:
            field_dict["document"] = document
        if stated is not UNSET:
            field_dict["stated"] = stated
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if error is not UNSET:
            field_dict["error"] = error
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
        if rows is not UNSET:
            field_dict["rows"] = rows
        if reach is not UNSET:
            field_dict["reach"] = reach

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.statement_line import StatementLine
        from ..models.statement_message import StatementMessage
        from ..models.statement_reach import StatementReach
        from ..models.statement_result_row import StatementResultRow
        from ..models.supplier_statement_view_columns import (
            SupplierStatementViewColumns,
        )
        from ..models.supplier_statement_view_document import (
            SupplierStatementViewDocument,
        )
        from ..models.supplier_statement_view_error_params import (
            SupplierStatementViewErrorParams,
        )
        from ..models.supplier_statement_view_skipped_item import (
            SupplierStatementViewSkippedItem,
        )
        from ..models.supplier_statement_view_stated import SupplierStatementViewStated
        from ..models.supplier_statement_view_summary import (
            SupplierStatementViewSummary,
        )

        d = src_dict.copy()
        id = d.pop("id")

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        file_name = d.pop("fileName", UNSET)

        statement_date = d.pop("statementDate", UNSET)

        currency = d.pop("currency", UNSET)

        closing_balance = d.pop("closingBalance", UNSET)

        _closing_balance_source = d.pop("closingBalanceSource", UNSET)
        closing_balance_source: Union[Unset, SupplierStatementViewClosingBalanceSource]
        if isinstance(_closing_balance_source, Unset):
            closing_balance_source = UNSET
        else:
            closing_balance_source = (
                check_supplier_statement_view_closing_balance_source(
                    _closing_balance_source
                )
            )

        running_balance = d.pop("runningBalance", UNSET)

        _columns = d.pop("columns", UNSET)
        columns: Union[Unset, SupplierStatementViewColumns]
        if isinstance(_columns, Unset):
            columns = UNSET
        else:
            columns = SupplierStatementViewColumns.from_dict(_columns)

        skipped = []
        _skipped = d.pop("skipped", UNSET)
        for skipped_item_data in _skipped or []:
            skipped_item = SupplierStatementViewSkippedItem.from_dict(skipped_item_data)

            skipped.append(skipped_item)

        lines = []
        _lines = d.pop("lines", UNSET)
        for lines_item_data in _lines or []:
            lines_item = StatementLine.from_dict(lines_item_data)

            lines.append(lines_item)

        _summary = d.pop("summary", UNSET)
        summary: Union[Unset, SupplierStatementViewSummary]
        if isinstance(_summary, Unset):
            summary = UNSET
        else:
            summary = SupplierStatementViewSummary.from_dict(_summary)

        checked_at = d.pop("checkedAt", UNSET)

        created_at = d.pop("createdAt", UNSET)

        created_by = d.pop("createdBy", UNSET)

        created_by_name = d.pop("createdByName", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, SupplierStatementViewStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_statement_view_status(_status)

        _document = d.pop("document", UNSET)
        document: Union[Unset, SupplierStatementViewDocument]
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = SupplierStatementViewDocument.from_dict(_document)

        _stated = d.pop("stated", UNSET)
        stated: Union[Unset, SupplierStatementViewStated]
        if isinstance(_stated, Unset):
            stated = UNSET
        else:
            stated = SupplierStatementViewStated.from_dict(_stated)

        started_at = d.pop("startedAt", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        error = d.pop("error", UNSET)

        error_message_id = d.pop("errorMessageId", UNSET)

        _error_params = d.pop("errorParams", UNSET)
        error_params: Union[Unset, SupplierStatementViewErrorParams]
        if isinstance(_error_params, Unset):
            error_params = UNSET
        else:
            error_params = SupplierStatementViewErrorParams.from_dict(_error_params)

        messages = []
        _messages = d.pop("messages", UNSET)
        for messages_item_data in _messages or []:
            messages_item = StatementMessage.from_dict(messages_item_data)

            messages.append(messages_item)

        documents_requested_at = d.pop("documentsRequestedAt", UNSET)

        payment_details_sent_at = d.pop("paymentDetailsSentAt", UNSET)

        rows = []
        _rows = d.pop("rows", UNSET)
        for rows_item_data in _rows or []:
            rows_item = StatementResultRow.from_dict(rows_item_data)

            rows.append(rows_item)

        _reach = d.pop("reach", UNSET)
        reach: Union[Unset, StatementReach]
        if isinstance(_reach, Unset):
            reach = UNSET
        else:
            reach = StatementReach.from_dict(_reach)

        supplier_statement_view = cls(
            id=id,
            supplier_connection_id=supplier_connection_id,
            supplier_name=supplier_name,
            supplier_org_id=supplier_org_id,
            file_name=file_name,
            statement_date=statement_date,
            currency=currency,
            closing_balance=closing_balance,
            closing_balance_source=closing_balance_source,
            running_balance=running_balance,
            columns=columns,
            skipped=skipped,
            lines=lines,
            summary=summary,
            checked_at=checked_at,
            created_at=created_at,
            created_by=created_by,
            created_by_name=created_by_name,
            status=status,
            document=document,
            stated=stated,
            started_at=started_at,
            finished_at=finished_at,
            error=error,
            error_message_id=error_message_id,
            error_params=error_params,
            messages=messages,
            documents_requested_at=documents_requested_at,
            payment_details_sent_at=payment_details_sent_at,
            rows=rows,
            reach=reach,
        )

        supplier_statement_view.additional_properties = d
        return supplier_statement_view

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
