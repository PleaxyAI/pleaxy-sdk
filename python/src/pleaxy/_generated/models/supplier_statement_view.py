from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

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
        supplier_connection_id (str | Unset):
        supplier_name (str | Unset):
        supplier_org_id (str | Unset):
        file_name (str | Unset):
        statement_date (str | Unset):
        currency (str | Unset):
        closing_balance (float | Unset):
        closing_balance_source (SupplierStatementViewClosingBalanceSource | Unset):
        running_balance (bool | Unset):
        columns (SupplierStatementViewColumns | Unset):
        skipped (list[SupplierStatementViewSkippedItem] | Unset):
        lines (list[StatementLine] | Unset):
        summary (SupplierStatementViewSummary | Unset):
        checked_at (str | Unset):
        created_at (str | Unset):
        created_by (str | Unset):
        created_by_name (str | Unset):
        status (SupplierStatementViewStatus | Unset):
        document (SupplierStatementViewDocument | Unset):
        stated (SupplierStatementViewStated | Unset):
        started_at (str | Unset):
        finished_at (str | Unset):
        error (str | Unset):
        error_message_id (str | Unset):
        error_params (SupplierStatementViewErrorParams | Unset):
        messages (list[StatementMessage] | Unset):
        documents_requested_at (str | Unset):
        payment_details_sent_at (str | Unset):
        rows (list[StatementResultRow] | Unset):
        reach (StatementReach | Unset):
    """

    id: str
    supplier_connection_id: str | Unset = UNSET
    supplier_name: str | Unset = UNSET
    supplier_org_id: str | Unset = UNSET
    file_name: str | Unset = UNSET
    statement_date: str | Unset = UNSET
    currency: str | Unset = UNSET
    closing_balance: float | Unset = UNSET
    closing_balance_source: SupplierStatementViewClosingBalanceSource | Unset = UNSET
    running_balance: bool | Unset = UNSET
    columns: SupplierStatementViewColumns | Unset = UNSET
    skipped: list[SupplierStatementViewSkippedItem] | Unset = UNSET
    lines: list[StatementLine] | Unset = UNSET
    summary: SupplierStatementViewSummary | Unset = UNSET
    checked_at: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by: str | Unset = UNSET
    created_by_name: str | Unset = UNSET
    status: SupplierStatementViewStatus | Unset = UNSET
    document: SupplierStatementViewDocument | Unset = UNSET
    stated: SupplierStatementViewStated | Unset = UNSET
    started_at: str | Unset = UNSET
    finished_at: str | Unset = UNSET
    error: str | Unset = UNSET
    error_message_id: str | Unset = UNSET
    error_params: SupplierStatementViewErrorParams | Unset = UNSET
    messages: list[StatementMessage] | Unset = UNSET
    documents_requested_at: str | Unset = UNSET
    payment_details_sent_at: str | Unset = UNSET
    rows: list[StatementResultRow] | Unset = UNSET
    reach: StatementReach | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        supplier_connection_id = self.supplier_connection_id

        supplier_name = self.supplier_name

        supplier_org_id = self.supplier_org_id

        file_name = self.file_name

        statement_date = self.statement_date

        currency = self.currency

        closing_balance = self.closing_balance

        closing_balance_source: str | Unset = UNSET
        if not isinstance(self.closing_balance_source, Unset):
            closing_balance_source = self.closing_balance_source

        running_balance = self.running_balance

        columns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = self.columns.to_dict()

        skipped: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped, Unset):
            skipped = []
            for skipped_item_data in self.skipped:
                skipped_item = skipped_item_data.to_dict()
                skipped.append(skipped_item)

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        checked_at = self.checked_at

        created_at = self.created_at

        created_by = self.created_by

        created_by_name = self.created_by_name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        stated: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stated, Unset):
            stated = self.stated.to_dict()

        started_at = self.started_at

        finished_at = self.finished_at

        error = self.error

        error_message_id = self.error_message_id

        error_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error_params, Unset):
            error_params = self.error_params.to_dict()

        messages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.messages, Unset):
            messages = []
            for messages_item_data in self.messages:
                messages_item = messages_item_data.to_dict()
                messages.append(messages_item)

        documents_requested_at = self.documents_requested_at

        payment_details_sent_at = self.payment_details_sent_at

        rows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data.to_dict()
                rows.append(rows_item)

        reach: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reach, Unset):
            reach = self.reach.to_dict()

        field_dict: dict[str, Any] = {}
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
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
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

        d = dict(src_dict)
        id = d.pop("id")

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        file_name = d.pop("fileName", UNSET)

        statement_date = d.pop("statementDate", UNSET)

        currency = d.pop("currency", UNSET)

        closing_balance = d.pop("closingBalance", UNSET)

        _closing_balance_source = d.pop("closingBalanceSource", UNSET)
        closing_balance_source: SupplierStatementViewClosingBalanceSource | Unset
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
        columns: SupplierStatementViewColumns | Unset
        if isinstance(_columns, Unset):
            columns = UNSET
        else:
            columns = SupplierStatementViewColumns.from_dict(_columns)

        _skipped = d.pop("skipped", UNSET)
        skipped: list[SupplierStatementViewSkippedItem] | Unset = UNSET
        if _skipped is not UNSET:
            skipped = []
            for skipped_item_data in _skipped:
                skipped_item = SupplierStatementViewSkippedItem.from_dict(
                    skipped_item_data
                )

                skipped.append(skipped_item)

        _lines = d.pop("lines", UNSET)
        lines: list[StatementLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = StatementLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _summary = d.pop("summary", UNSET)
        summary: SupplierStatementViewSummary | Unset
        if isinstance(_summary, Unset):
            summary = UNSET
        else:
            summary = SupplierStatementViewSummary.from_dict(_summary)

        checked_at = d.pop("checkedAt", UNSET)

        created_at = d.pop("createdAt", UNSET)

        created_by = d.pop("createdBy", UNSET)

        created_by_name = d.pop("createdByName", UNSET)

        _status = d.pop("status", UNSET)
        status: SupplierStatementViewStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_statement_view_status(_status)

        _document = d.pop("document", UNSET)
        document: SupplierStatementViewDocument | Unset
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = SupplierStatementViewDocument.from_dict(_document)

        _stated = d.pop("stated", UNSET)
        stated: SupplierStatementViewStated | Unset
        if isinstance(_stated, Unset):
            stated = UNSET
        else:
            stated = SupplierStatementViewStated.from_dict(_stated)

        started_at = d.pop("startedAt", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        error = d.pop("error", UNSET)

        error_message_id = d.pop("errorMessageId", UNSET)

        _error_params = d.pop("errorParams", UNSET)
        error_params: SupplierStatementViewErrorParams | Unset
        if isinstance(_error_params, Unset):
            error_params = UNSET
        else:
            error_params = SupplierStatementViewErrorParams.from_dict(_error_params)

        _messages = d.pop("messages", UNSET)
        messages: list[StatementMessage] | Unset = UNSET
        if _messages is not UNSET:
            messages = []
            for messages_item_data in _messages:
                messages_item = StatementMessage.from_dict(messages_item_data)

                messages.append(messages_item)

        documents_requested_at = d.pop("documentsRequestedAt", UNSET)

        payment_details_sent_at = d.pop("paymentDetailsSentAt", UNSET)

        _rows = d.pop("rows", UNSET)
        rows: list[StatementResultRow] | Unset = UNSET
        if _rows is not UNSET:
            rows = []
            for rows_item_data in _rows:
                rows_item = StatementResultRow.from_dict(rows_item_data)

                rows.append(rows_item)

        _reach = d.pop("reach", UNSET)
        reach: StatementReach | Unset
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
