from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_commitment_finding import AiCommitmentFinding
    from ..models.cap_finding import CapFinding
    from ..models.commitment_finding import CommitmentFinding
    from ..models.pace_finding import PaceFinding
    from ..models.spike_finding import SpikeFinding
    from ..models.tier_finding import TierFinding
    from ..models.usage_alert_view_body_params import UsageAlertViewBodyParams
    from ..models.usage_alert_view_title_params import UsageAlertViewTitleParams


T = TypeVar("T", bound="UsageAlertView")


@_attrs_define
class UsageAlertView:
    """
    Attributes:
        key (str | Unset):
        finding (AiCommitmentFinding | CapFinding | CommitmentFinding | PaceFinding | SpikeFinding | TierFinding |
            Unset):
        title (str | Unset):
        title_message_id (str | Unset):
        title_params (UsageAlertViewTitleParams | Unset):
        body (str | Unset):
        body_message_id (str | Unset):
        body_params (UsageAlertViewBodyParams | Unset):
        sent_at (str | Unset):
    """

    key: str | Unset = UNSET
    finding: (
        AiCommitmentFinding
        | CapFinding
        | CommitmentFinding
        | PaceFinding
        | SpikeFinding
        | TierFinding
        | Unset
    ) = UNSET
    title: str | Unset = UNSET
    title_message_id: str | Unset = UNSET
    title_params: UsageAlertViewTitleParams | Unset = UNSET
    body: str | Unset = UNSET
    body_message_id: str | Unset = UNSET
    body_params: UsageAlertViewBodyParams | Unset = UNSET
    sent_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.cap_finding import CapFinding
        from ..models.commitment_finding import CommitmentFinding
        from ..models.pace_finding import PaceFinding
        from ..models.spike_finding import SpikeFinding
        from ..models.tier_finding import TierFinding

        key = self.key

        finding: dict[str, Any] | Unset
        if isinstance(self.finding, Unset):
            finding = UNSET
        elif (
            isinstance(self.finding, SpikeFinding)
            or isinstance(self.finding, PaceFinding)
            or isinstance(self.finding, CapFinding)
            or isinstance(self.finding, TierFinding)
            or isinstance(self.finding, CommitmentFinding)
        ):
            finding = self.finding.to_dict()
        else:
            finding = self.finding.to_dict()

        title = self.title

        title_message_id = self.title_message_id

        title_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.title_params, Unset):
            title_params = self.title_params.to_dict()

        body = self.body

        body_message_id = self.body_message_id

        body_params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.body_params, Unset):
            body_params = self.body_params.to_dict()

        sent_at = self.sent_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if finding is not UNSET:
            field_dict["finding"] = finding
        if title is not UNSET:
            field_dict["title"] = title
        if title_message_id is not UNSET:
            field_dict["titleMessageId"] = title_message_id
        if title_params is not UNSET:
            field_dict["titleParams"] = title_params
        if body is not UNSET:
            field_dict["body"] = body
        if body_message_id is not UNSET:
            field_dict["bodyMessageId"] = body_message_id
        if body_params is not UNSET:
            field_dict["bodyParams"] = body_params
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_commitment_finding import AiCommitmentFinding
        from ..models.cap_finding import CapFinding
        from ..models.commitment_finding import CommitmentFinding
        from ..models.pace_finding import PaceFinding
        from ..models.spike_finding import SpikeFinding
        from ..models.tier_finding import TierFinding
        from ..models.usage_alert_view_body_params import UsageAlertViewBodyParams
        from ..models.usage_alert_view_title_params import UsageAlertViewTitleParams

        d = dict(src_dict)
        key = d.pop("key", UNSET)

        def _parse_finding(
            data: object,
        ) -> (
            AiCommitmentFinding
            | CapFinding
            | CommitmentFinding
            | PaceFinding
            | SpikeFinding
            | TierFinding
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                finding_type_0 = SpikeFinding.from_dict(data)

                return finding_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                finding_type_1 = PaceFinding.from_dict(data)

                return finding_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                finding_type_2 = CapFinding.from_dict(data)

                return finding_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                finding_type_3 = TierFinding.from_dict(data)

                return finding_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                finding_type_4 = CommitmentFinding.from_dict(data)

                return finding_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            finding_type_5 = AiCommitmentFinding.from_dict(data)

            return finding_type_5

        finding = _parse_finding(d.pop("finding", UNSET))

        title = d.pop("title", UNSET)

        title_message_id = d.pop("titleMessageId", UNSET)

        _title_params = d.pop("titleParams", UNSET)
        title_params: UsageAlertViewTitleParams | Unset
        if isinstance(_title_params, Unset):
            title_params = UNSET
        else:
            title_params = UsageAlertViewTitleParams.from_dict(_title_params)

        body = d.pop("body", UNSET)

        body_message_id = d.pop("bodyMessageId", UNSET)

        _body_params = d.pop("bodyParams", UNSET)
        body_params: UsageAlertViewBodyParams | Unset
        if isinstance(_body_params, Unset):
            body_params = UNSET
        else:
            body_params = UsageAlertViewBodyParams.from_dict(_body_params)

        sent_at = d.pop("sentAt", UNSET)

        usage_alert_view = cls(
            key=key,
            finding=finding,
            title=title,
            title_message_id=title_message_id,
            title_params=title_params,
            body=body,
            body_message_id=body_message_id,
            body_params=body_params,
            sent_at=sent_at,
        )

        usage_alert_view.additional_properties = d
        return usage_alert_view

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
