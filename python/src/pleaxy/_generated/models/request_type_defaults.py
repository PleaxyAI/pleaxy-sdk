from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.request_type_defaults_line_type import (
    RequestTypeDefaultsLineType,
    check_request_type_defaults_line_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RequestTypeDefaults")


@_attrs_define
class RequestTypeDefaults:
    """
    Attributes:
        gl_code (str | Unset):
        line_type (RequestTypeDefaultsLineType | Unset):
    """

    gl_code: str | Unset = UNSET
    line_type: RequestTypeDefaultsLineType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gl_code = self.gl_code

        line_type: str | Unset = UNSET
        if not isinstance(self.line_type, Unset):
            line_type = self.line_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if gl_code is not UNSET:
            field_dict["glCode"] = gl_code
        if line_type is not UNSET:
            field_dict["lineType"] = line_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        gl_code = d.pop("glCode", UNSET)

        _line_type = d.pop("lineType", UNSET)
        line_type: RequestTypeDefaultsLineType | Unset
        if isinstance(_line_type, Unset):
            line_type = UNSET
        else:
            line_type = check_request_type_defaults_line_type(_line_type)

        request_type_defaults = cls(
            gl_code=gl_code,
            line_type=line_type,
        )

        request_type_defaults.additional_properties = d
        return request_type_defaults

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
