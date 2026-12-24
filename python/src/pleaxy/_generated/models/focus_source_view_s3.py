from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="FocusSourceViewS3")


@_attrs_define
class FocusSourceViewS3:
    """
    Attributes:
        endpoint (str | Unset):
        region (str | Unset):
        bucket (str | Unset):
        prefix (str | Unset):
        access_key_id (str | Unset):
        key_hint (str | Unset):
    """

    endpoint: str | Unset = UNSET
    region: str | Unset = UNSET
    bucket: str | Unset = UNSET
    prefix: str | Unset = UNSET
    access_key_id: str | Unset = UNSET
    key_hint: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        endpoint = self.endpoint

        region = self.region

        bucket = self.bucket

        prefix = self.prefix

        access_key_id = self.access_key_id

        key_hint = self.key_hint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if region is not UNSET:
            field_dict["region"] = region
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if access_key_id is not UNSET:
            field_dict["accessKeyId"] = access_key_id
        if key_hint is not UNSET:
            field_dict["keyHint"] = key_hint

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        endpoint = d.pop("endpoint", UNSET)

        region = d.pop("region", UNSET)

        bucket = d.pop("bucket", UNSET)

        prefix = d.pop("prefix", UNSET)

        access_key_id = d.pop("accessKeyId", UNSET)

        key_hint = d.pop("keyHint", UNSET)

        focus_source_view_s3 = cls(
            endpoint=endpoint,
            region=region,
            bucket=bucket,
            prefix=prefix,
            access_key_id=access_key_id,
            key_hint=key_hint,
        )

        focus_source_view_s3.additional_properties = d
        return focus_source_view_s3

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
