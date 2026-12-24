from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.validate_feed_invoice_result_credit_note_document_type import (
    ValidateFeedInvoiceResultCreditNoteDocumentType,
    check_validate_feed_invoice_result_credit_note_document_type,
)
from ..models.validate_feed_invoice_result_credit_note_submitted_format import (
    ValidateFeedInvoiceResultCreditNoteSubmittedFormat,
    check_validate_feed_invoice_result_credit_note_submitted_format,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.validate_feed_invoice_result_credit_note_credit_note import (
        ValidateFeedInvoiceResultCreditNoteCreditNote,
    )
    from ..models.validate_feed_invoice_result_credit_note_replay_type_0 import (
        ValidateFeedInvoiceResultCreditNoteReplayType0,
    )
    from ..models.validate_feed_invoice_result_credit_note_warnings_item import (
        ValidateFeedInvoiceResultCreditNoteWarningsItem,
    )


T = TypeVar("T", bound="ValidateFeedInvoiceResultCreditNote")


@_attrs_define
class ValidateFeedInvoiceResultCreditNote:
    """
    Attributes:
        valid (bool | Unset):
        document_type (ValidateFeedInvoiceResultCreditNoteDocumentType | Unset):
        feed_enabled (bool | Unset):
        submitted_format (ValidateFeedInvoiceResultCreditNoteSubmittedFormat | Unset):
        credit_note (ValidateFeedInvoiceResultCreditNoteCreditNote | Unset):
        replay (None | Unset | ValidateFeedInvoiceResultCreditNoteReplayType0):
        warnings (list[ValidateFeedInvoiceResultCreditNoteWarningsItem] | Unset):
    """

    valid: bool | Unset = UNSET
    document_type: ValidateFeedInvoiceResultCreditNoteDocumentType | Unset = UNSET
    feed_enabled: bool | Unset = UNSET
    submitted_format: ValidateFeedInvoiceResultCreditNoteSubmittedFormat | Unset = UNSET
    credit_note: ValidateFeedInvoiceResultCreditNoteCreditNote | Unset = UNSET
    replay: None | Unset | ValidateFeedInvoiceResultCreditNoteReplayType0 = UNSET
    warnings: list[ValidateFeedInvoiceResultCreditNoteWarningsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.validate_feed_invoice_result_credit_note_replay_type_0 import (
            ValidateFeedInvoiceResultCreditNoteReplayType0,
        )

        valid = self.valid

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        feed_enabled = self.feed_enabled

        submitted_format: str | Unset = UNSET
        if not isinstance(self.submitted_format, Unset):
            submitted_format = self.submitted_format

        credit_note: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit_note, Unset):
            credit_note = self.credit_note.to_dict()

        replay: dict[str, Any] | None | Unset
        if isinstance(self.replay, Unset):
            replay = UNSET
        elif isinstance(self.replay, ValidateFeedInvoiceResultCreditNoteReplayType0):
            replay = self.replay.to_dict()
        else:
            replay = self.replay

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if valid is not UNSET:
            field_dict["valid"] = valid
        if document_type is not UNSET:
            field_dict["documentType"] = document_type
        if feed_enabled is not UNSET:
            field_dict["feedEnabled"] = feed_enabled
        if submitted_format is not UNSET:
            field_dict["submittedFormat"] = submitted_format
        if credit_note is not UNSET:
            field_dict["creditNote"] = credit_note
        if replay is not UNSET:
            field_dict["replay"] = replay
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.validate_feed_invoice_result_credit_note_credit_note import (
            ValidateFeedInvoiceResultCreditNoteCreditNote,
        )
        from ..models.validate_feed_invoice_result_credit_note_replay_type_0 import (
            ValidateFeedInvoiceResultCreditNoteReplayType0,
        )
        from ..models.validate_feed_invoice_result_credit_note_warnings_item import (
            ValidateFeedInvoiceResultCreditNoteWarningsItem,
        )

        d = dict(src_dict)
        valid = d.pop("valid", UNSET)

        _document_type = d.pop("documentType", UNSET)
        document_type: ValidateFeedInvoiceResultCreditNoteDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = (
                check_validate_feed_invoice_result_credit_note_document_type(
                    _document_type
                )
            )

        feed_enabled = d.pop("feedEnabled", UNSET)

        _submitted_format = d.pop("submittedFormat", UNSET)
        submitted_format: ValidateFeedInvoiceResultCreditNoteSubmittedFormat | Unset
        if isinstance(_submitted_format, Unset):
            submitted_format = UNSET
        else:
            submitted_format = (
                check_validate_feed_invoice_result_credit_note_submitted_format(
                    _submitted_format
                )
            )

        _credit_note = d.pop("creditNote", UNSET)
        credit_note: ValidateFeedInvoiceResultCreditNoteCreditNote | Unset
        if isinstance(_credit_note, Unset):
            credit_note = UNSET
        else:
            credit_note = ValidateFeedInvoiceResultCreditNoteCreditNote.from_dict(
                _credit_note
            )

        def _parse_replay(
            data: object,
        ) -> None | Unset | ValidateFeedInvoiceResultCreditNoteReplayType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                replay_type_0 = (
                    ValidateFeedInvoiceResultCreditNoteReplayType0.from_dict(data)
                )

                return replay_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | Unset | ValidateFeedInvoiceResultCreditNoteReplayType0, data
            )

        replay = _parse_replay(d.pop("replay", UNSET))

        _warnings = d.pop("warnings", UNSET)
        warnings: list[ValidateFeedInvoiceResultCreditNoteWarningsItem] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = (
                    ValidateFeedInvoiceResultCreditNoteWarningsItem.from_dict(
                        warnings_item_data
                    )
                )

                warnings.append(warnings_item)

        validate_feed_invoice_result_credit_note = cls(
            valid=valid,
            document_type=document_type,
            feed_enabled=feed_enabled,
            submitted_format=submitted_format,
            credit_note=credit_note,
            replay=replay,
            warnings=warnings,
        )

        validate_feed_invoice_result_credit_note.additional_properties = d
        return validate_feed_invoice_result_credit_note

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
