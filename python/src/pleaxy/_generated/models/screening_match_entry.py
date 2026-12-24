from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.screening_match_entry_kind import (
    ScreeningMatchEntryKind,
    check_screening_match_entry_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.screening_match_entry_identifiers_item import (
        ScreeningMatchEntryIdentifiersItem,
    )


T = TypeVar("T", bound="ScreeningMatchEntry")


@_attrs_define
class ScreeningMatchEntry:
    """
    Attributes:
        kind (ScreeningMatchEntryKind | Unset):
        names (list[str] | Unset):
        countries (list[str] | Unset):
        programmes (list[str] | Unset):
        identifiers (list[ScreeningMatchEntryIdentifiersItem] | Unset):
        listed_on (str | Unset):
    """

    kind: ScreeningMatchEntryKind | Unset = UNSET
    names: list[str] | Unset = UNSET
    countries: list[str] | Unset = UNSET
    programmes: list[str] | Unset = UNSET
    identifiers: list[ScreeningMatchEntryIdentifiersItem] | Unset = UNSET
    listed_on: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        names: list[str] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names

        countries: list[str] | Unset = UNSET
        if not isinstance(self.countries, Unset):
            countries = self.countries

        programmes: list[str] | Unset = UNSET
        if not isinstance(self.programmes, Unset):
            programmes = self.programmes

        identifiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifiers, Unset):
            identifiers = []
            for identifiers_item_data in self.identifiers:
                identifiers_item = identifiers_item_data.to_dict()
                identifiers.append(identifiers_item)

        listed_on = self.listed_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if names is not UNSET:
            field_dict["names"] = names
        if countries is not UNSET:
            field_dict["countries"] = countries
        if programmes is not UNSET:
            field_dict["programmes"] = programmes
        if identifiers is not UNSET:
            field_dict["identifiers"] = identifiers
        if listed_on is not UNSET:
            field_dict["listedOn"] = listed_on

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.screening_match_entry_identifiers_item import (
            ScreeningMatchEntryIdentifiersItem,
        )

        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: ScreeningMatchEntryKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_screening_match_entry_kind(_kind)

        names = cast(list[str], d.pop("names", UNSET))

        countries = cast(list[str], d.pop("countries", UNSET))

        programmes = cast(list[str], d.pop("programmes", UNSET))

        _identifiers = d.pop("identifiers", UNSET)
        identifiers: list[ScreeningMatchEntryIdentifiersItem] | Unset = UNSET
        if _identifiers is not UNSET:
            identifiers = []
            for identifiers_item_data in _identifiers:
                identifiers_item = ScreeningMatchEntryIdentifiersItem.from_dict(
                    identifiers_item_data
                )

                identifiers.append(identifiers_item)

        listed_on = d.pop("listedOn", UNSET)

        screening_match_entry = cls(
            kind=kind,
            names=names,
            countries=countries,
            programmes=programmes,
            identifiers=identifiers,
            listed_on=listed_on,
        )

        screening_match_entry.additional_properties = d
        return screening_match_entry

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
