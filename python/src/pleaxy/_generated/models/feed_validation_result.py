from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.feed_validation_result_match_status_on_submit import (
    FeedValidationResultMatchStatusOnSubmit,
    check_feed_validation_result_match_status_on_submit,
)
from ..models.feed_validation_result_submitted_format import (
    FeedValidationResultSubmittedFormat,
    check_feed_validation_result_submitted_format,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feed_validation_result_findings_item import (
        FeedValidationResultFindingsItem,
    )
    from ..models.feed_validation_result_invoice import FeedValidationResultInvoice
    from ..models.feed_validation_result_replay_type_0 import (
        FeedValidationResultReplayType0,
    )
    from ..models.feed_validation_warning import FeedValidationWarning


T = TypeVar("T", bound="FeedValidationResult")


@_attrs_define
class FeedValidationResult:
    """
    Attributes:
        valid (bool | Unset):
        feed_enabled (bool | Unset):
        submitted_format (FeedValidationResultSubmittedFormat | Unset):
        invoice (FeedValidationResultInvoice | Unset):
        match_status_on_submit (FeedValidationResultMatchStatusOnSubmit | Unset):
        findings (list[FeedValidationResultFindingsItem] | Unset):
        replay (FeedValidationResultReplayType0 | None | Unset):
        warnings (list[FeedValidationWarning] | Unset):
    """

    valid: bool | Unset = UNSET
    feed_enabled: bool | Unset = UNSET
    submitted_format: FeedValidationResultSubmittedFormat | Unset = UNSET
    invoice: FeedValidationResultInvoice | Unset = UNSET
    match_status_on_submit: FeedValidationResultMatchStatusOnSubmit | Unset = UNSET
    findings: list[FeedValidationResultFindingsItem] | Unset = UNSET
    replay: FeedValidationResultReplayType0 | None | Unset = UNSET
    warnings: list[FeedValidationWarning] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.feed_validation_result_replay_type_0 import (
            FeedValidationResultReplayType0,
        )

        valid = self.valid

        feed_enabled = self.feed_enabled

        submitted_format: str | Unset = UNSET
        if not isinstance(self.submitted_format, Unset):
            submitted_format = self.submitted_format

        invoice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invoice, Unset):
            invoice = self.invoice.to_dict()

        match_status_on_submit: str | Unset = UNSET
        if not isinstance(self.match_status_on_submit, Unset):
            match_status_on_submit = self.match_status_on_submit

        findings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.findings, Unset):
            findings = []
            for findings_item_data in self.findings:
                findings_item = findings_item_data.to_dict()
                findings.append(findings_item)

        replay: dict[str, Any] | None | Unset
        if isinstance(self.replay, Unset):
            replay = UNSET
        elif isinstance(self.replay, FeedValidationResultReplayType0):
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
        if feed_enabled is not UNSET:
            field_dict["feedEnabled"] = feed_enabled
        if submitted_format is not UNSET:
            field_dict["submittedFormat"] = submitted_format
        if invoice is not UNSET:
            field_dict["invoice"] = invoice
        if match_status_on_submit is not UNSET:
            field_dict["matchStatusOnSubmit"] = match_status_on_submit
        if findings is not UNSET:
            field_dict["findings"] = findings
        if replay is not UNSET:
            field_dict["replay"] = replay
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.feed_validation_result_findings_item import (
            FeedValidationResultFindingsItem,
        )
        from ..models.feed_validation_result_invoice import FeedValidationResultInvoice
        from ..models.feed_validation_result_replay_type_0 import (
            FeedValidationResultReplayType0,
        )
        from ..models.feed_validation_warning import FeedValidationWarning

        d = dict(src_dict)
        valid = d.pop("valid", UNSET)

        feed_enabled = d.pop("feedEnabled", UNSET)

        _submitted_format = d.pop("submittedFormat", UNSET)
        submitted_format: FeedValidationResultSubmittedFormat | Unset
        if isinstance(_submitted_format, Unset):
            submitted_format = UNSET
        else:
            submitted_format = check_feed_validation_result_submitted_format(
                _submitted_format
            )

        _invoice = d.pop("invoice", UNSET)
        invoice: FeedValidationResultInvoice | Unset
        if isinstance(_invoice, Unset):
            invoice = UNSET
        else:
            invoice = FeedValidationResultInvoice.from_dict(_invoice)

        _match_status_on_submit = d.pop("matchStatusOnSubmit", UNSET)
        match_status_on_submit: FeedValidationResultMatchStatusOnSubmit | Unset
        if isinstance(_match_status_on_submit, Unset):
            match_status_on_submit = UNSET
        else:
            match_status_on_submit = (
                check_feed_validation_result_match_status_on_submit(
                    _match_status_on_submit
                )
            )

        _findings = d.pop("findings", UNSET)
        findings: list[FeedValidationResultFindingsItem] | Unset = UNSET
        if _findings is not UNSET:
            findings = []
            for findings_item_data in _findings:
                findings_item = FeedValidationResultFindingsItem.from_dict(
                    findings_item_data
                )

                findings.append(findings_item)

        def _parse_replay(
            data: object,
        ) -> FeedValidationResultReplayType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                replay_type_0 = FeedValidationResultReplayType0.from_dict(data)

                return replay_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FeedValidationResultReplayType0 | None | Unset, data)

        replay = _parse_replay(d.pop("replay", UNSET))

        _warnings = d.pop("warnings", UNSET)
        warnings: list[FeedValidationWarning] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = FeedValidationWarning.from_dict(warnings_item_data)

                warnings.append(warnings_item)

        feed_validation_result = cls(
            valid=valid,
            feed_enabled=feed_enabled,
            submitted_format=submitted_format,
            invoice=invoice,
            match_status_on_submit=match_status_on_submit,
            findings=findings,
            replay=replay,
            warnings=warnings,
        )

        feed_validation_result.additional_properties = d
        return feed_validation_result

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
