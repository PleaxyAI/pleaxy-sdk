from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pace_finding_last_month_source import (
    PaceFindingLastMonthSource,
    check_pace_finding_last_month_source,
)
from ..models.pace_finding_type import PaceFindingType, check_pace_finding_type
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pace_finding_subject_type_0 import PaceFindingSubjectType0
    from ..models.pace_finding_subject_type_1 import PaceFindingSubjectType1
    from ..models.pace_finding_subject_type_2 import PaceFindingSubjectType2
    from ..models.pace_finding_subject_type_3 import PaceFindingSubjectType3


T = TypeVar("T", bound="PaceFinding")


@_attrs_define
class PaceFinding:
    """
    Attributes:
        type_ (PaceFindingType | Unset):
        subject (PaceFindingSubjectType0 | PaceFindingSubjectType1 | PaceFindingSubjectType2 | PaceFindingSubjectType3 |
            Unset):
        month_to_date (float | Unset):
        as_of (str | Unset):
        projected (float | Unset):
        last_month (float | Unset):
        last_month_source (PaceFindingLastMonthSource | Unset):
        rise_pct (float | Unset):
        excess (float | Unset):
    """

    type_: PaceFindingType | Unset = UNSET
    subject: (
        PaceFindingSubjectType0
        | PaceFindingSubjectType1
        | PaceFindingSubjectType2
        | PaceFindingSubjectType3
        | Unset
    ) = UNSET
    month_to_date: float | Unset = UNSET
    as_of: str | Unset = UNSET
    projected: float | Unset = UNSET
    last_month: float | Unset = UNSET
    last_month_source: PaceFindingLastMonthSource | Unset = UNSET
    rise_pct: float | Unset = UNSET
    excess: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.pace_finding_subject_type_0 import PaceFindingSubjectType0
        from ..models.pace_finding_subject_type_1 import PaceFindingSubjectType1
        from ..models.pace_finding_subject_type_2 import PaceFindingSubjectType2

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        subject: dict[str, Any] | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        elif (
            isinstance(self.subject, PaceFindingSubjectType0)
            or isinstance(self.subject, PaceFindingSubjectType1)
            or isinstance(self.subject, PaceFindingSubjectType2)
        ):
            subject = self.subject.to_dict()
        else:
            subject = self.subject.to_dict()

        month_to_date = self.month_to_date

        as_of = self.as_of

        projected = self.projected

        last_month = self.last_month

        last_month_source: str | Unset = UNSET
        if not isinstance(self.last_month_source, Unset):
            last_month_source = self.last_month_source

        rise_pct = self.rise_pct

        excess = self.excess

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if subject is not UNSET:
            field_dict["subject"] = subject
        if month_to_date is not UNSET:
            field_dict["monthToDate"] = month_to_date
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if projected is not UNSET:
            field_dict["projected"] = projected
        if last_month is not UNSET:
            field_dict["lastMonth"] = last_month
        if last_month_source is not UNSET:
            field_dict["lastMonthSource"] = last_month_source
        if rise_pct is not UNSET:
            field_dict["risePct"] = rise_pct
        if excess is not UNSET:
            field_dict["excess"] = excess

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pace_finding_subject_type_0 import PaceFindingSubjectType0
        from ..models.pace_finding_subject_type_1 import PaceFindingSubjectType1
        from ..models.pace_finding_subject_type_2 import PaceFindingSubjectType2
        from ..models.pace_finding_subject_type_3 import PaceFindingSubjectType3

        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: PaceFindingType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_pace_finding_type(_type_)

        def _parse_subject(
            data: object,
        ) -> (
            PaceFindingSubjectType0
            | PaceFindingSubjectType1
            | PaceFindingSubjectType2
            | PaceFindingSubjectType3
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                subject_type_0 = PaceFindingSubjectType0.from_dict(data)

                return subject_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                subject_type_1 = PaceFindingSubjectType1.from_dict(data)

                return subject_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                subject_type_2 = PaceFindingSubjectType2.from_dict(data)

                return subject_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            subject_type_3 = PaceFindingSubjectType3.from_dict(data)

            return subject_type_3

        subject = _parse_subject(d.pop("subject", UNSET))

        month_to_date = d.pop("monthToDate", UNSET)

        as_of = d.pop("asOf", UNSET)

        projected = d.pop("projected", UNSET)

        last_month = d.pop("lastMonth", UNSET)

        _last_month_source = d.pop("lastMonthSource", UNSET)
        last_month_source: PaceFindingLastMonthSource | Unset
        if isinstance(_last_month_source, Unset):
            last_month_source = UNSET
        else:
            last_month_source = check_pace_finding_last_month_source(_last_month_source)

        rise_pct = d.pop("risePct", UNSET)

        excess = d.pop("excess", UNSET)

        pace_finding = cls(
            type_=type_,
            subject=subject,
            month_to_date=month_to_date,
            as_of=as_of,
            projected=projected,
            last_month=last_month,
            last_month_source=last_month_source,
            rise_pct=rise_pct,
            excess=excess,
        )

        pace_finding.additional_properties = d
        return pace_finding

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
