from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.update_org_profile_input_geography_preset_id import (
    UpdateOrgProfileInputGeographyPresetId,
    check_update_org_profile_input_geography_preset_id,
)
from ..models.update_org_profile_input_locale import (
    UpdateOrgProfileInputLocale,
    check_update_org_profile_input_locale,
)
from ..models.update_org_profile_input_sells_categories_item import (
    UpdateOrgProfileInputSellsCategoriesItem,
    check_update_org_profile_input_sells_categories_item,
)
from ..models.update_org_profile_input_sells_segments_item import (
    UpdateOrgProfileInputSellsSegmentsItem,
    check_update_org_profile_input_sells_segments_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.e_invoicing_settings_input import EInvoicingSettingsInput
    from ..models.postal_address_input import PostalAddressInput


T = TypeVar("T", bound="UpdateOrgProfileInput")


@_attrs_define
class UpdateOrgProfileInput:
    """
    Attributes:
        sells_categories (list[UpdateOrgProfileInputSellsCategoriesItem] | Unset): Supplier profiles only (ignored for a
            buyer): what you sell, as Pleaxy category ids. The whole list each time; [] clears it. While you are listed in
            the directory, buyers that don't know you find you by these, and under the UN segments each category belongs to.
        sells_segments (list[UpdateOrgProfileInputSellsSegmentsItem] | Unset): Supplier profiles only (ignored for a
            buyer): what you sell, as two-digit UN standard (UNSPSC) segment codes, e.g. 43. The whole list each time; []
            clears it.
        region_name (str | Unset):
        company_name (str | Unset):
        billing_email (str | Unset):
        billing_address (str | Unset):
        billing_address_parts (PostalAddressInput | Unset):
        tax_id (str | Unset):
        currency (str | Unset):
        other_currencies (list[str] | Unset):
        payment_currencies (list[str] | Unset):
        primary_contact_name (str | Unset):
        primary_contact_email (str | Unset):
        countries (list[str] | Unset):
        time_zone (str | Unset):
        listed_in_directory (bool | Unset):
        locale (UpdateOrgProfileInputLocale | Unset):
        geography_preset_id (UpdateOrgProfileInputGeographyPresetId | Unset):
        e_invoicing (EInvoicingSettingsInput | Unset):
    """

    sells_categories: list[UpdateOrgProfileInputSellsCategoriesItem] | Unset = UNSET
    sells_segments: list[UpdateOrgProfileInputSellsSegmentsItem] | Unset = UNSET
    region_name: str | Unset = UNSET
    company_name: str | Unset = UNSET
    billing_email: str | Unset = UNSET
    billing_address: str | Unset = UNSET
    billing_address_parts: PostalAddressInput | Unset = UNSET
    tax_id: str | Unset = UNSET
    currency: str | Unset = UNSET
    other_currencies: list[str] | Unset = UNSET
    payment_currencies: list[str] | Unset = UNSET
    primary_contact_name: str | Unset = UNSET
    primary_contact_email: str | Unset = UNSET
    countries: list[str] | Unset = UNSET
    time_zone: str | Unset = UNSET
    listed_in_directory: bool | Unset = UNSET
    locale: UpdateOrgProfileInputLocale | Unset = UNSET
    geography_preset_id: UpdateOrgProfileInputGeographyPresetId | Unset = UNSET
    e_invoicing: EInvoicingSettingsInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sells_categories: list[str] | Unset = UNSET
        if not isinstance(self.sells_categories, Unset):
            sells_categories = []
            for sells_categories_item_data in self.sells_categories:
                sells_categories_item: str = sells_categories_item_data
                sells_categories.append(sells_categories_item)

        sells_segments: list[str] | Unset = UNSET
        if not isinstance(self.sells_segments, Unset):
            sells_segments = []
            for sells_segments_item_data in self.sells_segments:
                sells_segments_item: str = sells_segments_item_data
                sells_segments.append(sells_segments_item)

        region_name = self.region_name

        company_name = self.company_name

        billing_email = self.billing_email

        billing_address = self.billing_address

        billing_address_parts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_address_parts, Unset):
            billing_address_parts = self.billing_address_parts.to_dict()

        tax_id = self.tax_id

        currency = self.currency

        other_currencies: list[str] | Unset = UNSET
        if not isinstance(self.other_currencies, Unset):
            other_currencies = self.other_currencies

        payment_currencies: list[str] | Unset = UNSET
        if not isinstance(self.payment_currencies, Unset):
            payment_currencies = self.payment_currencies

        primary_contact_name = self.primary_contact_name

        primary_contact_email = self.primary_contact_email

        countries: list[str] | Unset = UNSET
        if not isinstance(self.countries, Unset):
            countries = self.countries

        time_zone = self.time_zone

        listed_in_directory = self.listed_in_directory

        locale: str | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale

        geography_preset_id: str | Unset = UNSET
        if not isinstance(self.geography_preset_id, Unset):
            geography_preset_id = self.geography_preset_id

        e_invoicing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.e_invoicing, Unset):
            e_invoicing = self.e_invoicing.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if sells_categories is not UNSET:
            field_dict["sellsCategories"] = sells_categories
        if sells_segments is not UNSET:
            field_dict["sellsSegments"] = sells_segments
        if region_name is not UNSET:
            field_dict["regionName"] = region_name
        if company_name is not UNSET:
            field_dict["companyName"] = company_name
        if billing_email is not UNSET:
            field_dict["billingEmail"] = billing_email
        if billing_address is not UNSET:
            field_dict["billingAddress"] = billing_address
        if billing_address_parts is not UNSET:
            field_dict["billingAddressParts"] = billing_address_parts
        if tax_id is not UNSET:
            field_dict["taxId"] = tax_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if other_currencies is not UNSET:
            field_dict["otherCurrencies"] = other_currencies
        if payment_currencies is not UNSET:
            field_dict["paymentCurrencies"] = payment_currencies
        if primary_contact_name is not UNSET:
            field_dict["primaryContactName"] = primary_contact_name
        if primary_contact_email is not UNSET:
            field_dict["primaryContactEmail"] = primary_contact_email
        if countries is not UNSET:
            field_dict["countries"] = countries
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if listed_in_directory is not UNSET:
            field_dict["listedInDirectory"] = listed_in_directory
        if locale is not UNSET:
            field_dict["locale"] = locale
        if geography_preset_id is not UNSET:
            field_dict["geographyPresetId"] = geography_preset_id
        if e_invoicing is not UNSET:
            field_dict["eInvoicing"] = e_invoicing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.e_invoicing_settings_input import EInvoicingSettingsInput
        from ..models.postal_address_input import PostalAddressInput

        d = dict(src_dict)
        _sells_categories = d.pop("sellsCategories", UNSET)
        sells_categories: list[UpdateOrgProfileInputSellsCategoriesItem] | Unset = UNSET
        if _sells_categories is not UNSET:
            sells_categories = []
            for sells_categories_item_data in _sells_categories:
                sells_categories_item = (
                    check_update_org_profile_input_sells_categories_item(
                        sells_categories_item_data
                    )
                )

                sells_categories.append(sells_categories_item)

        _sells_segments = d.pop("sellsSegments", UNSET)
        sells_segments: list[UpdateOrgProfileInputSellsSegmentsItem] | Unset = UNSET
        if _sells_segments is not UNSET:
            sells_segments = []
            for sells_segments_item_data in _sells_segments:
                sells_segments_item = (
                    check_update_org_profile_input_sells_segments_item(
                        sells_segments_item_data
                    )
                )

                sells_segments.append(sells_segments_item)

        region_name = d.pop("regionName", UNSET)

        company_name = d.pop("companyName", UNSET)

        billing_email = d.pop("billingEmail", UNSET)

        billing_address = d.pop("billingAddress", UNSET)

        _billing_address_parts = d.pop("billingAddressParts", UNSET)
        billing_address_parts: PostalAddressInput | Unset
        if isinstance(_billing_address_parts, Unset):
            billing_address_parts = UNSET
        else:
            billing_address_parts = PostalAddressInput.from_dict(_billing_address_parts)

        tax_id = d.pop("taxId", UNSET)

        currency = d.pop("currency", UNSET)

        other_currencies = cast(list[str], d.pop("otherCurrencies", UNSET))

        payment_currencies = cast(list[str], d.pop("paymentCurrencies", UNSET))

        primary_contact_name = d.pop("primaryContactName", UNSET)

        primary_contact_email = d.pop("primaryContactEmail", UNSET)

        countries = cast(list[str], d.pop("countries", UNSET))

        time_zone = d.pop("timeZone", UNSET)

        listed_in_directory = d.pop("listedInDirectory", UNSET)

        _locale = d.pop("locale", UNSET)
        locale: UpdateOrgProfileInputLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = check_update_org_profile_input_locale(_locale)

        _geography_preset_id = d.pop("geographyPresetId", UNSET)
        geography_preset_id: UpdateOrgProfileInputGeographyPresetId | Unset
        if isinstance(_geography_preset_id, Unset):
            geography_preset_id = UNSET
        else:
            geography_preset_id = check_update_org_profile_input_geography_preset_id(
                _geography_preset_id
            )

        _e_invoicing = d.pop("eInvoicing", UNSET)
        e_invoicing: EInvoicingSettingsInput | Unset
        if isinstance(_e_invoicing, Unset):
            e_invoicing = UNSET
        else:
            e_invoicing = EInvoicingSettingsInput.from_dict(_e_invoicing)

        update_org_profile_input = cls(
            sells_categories=sells_categories,
            sells_segments=sells_segments,
            region_name=region_name,
            company_name=company_name,
            billing_email=billing_email,
            billing_address=billing_address,
            billing_address_parts=billing_address_parts,
            tax_id=tax_id,
            currency=currency,
            other_currencies=other_currencies,
            payment_currencies=payment_currencies,
            primary_contact_name=primary_contact_name,
            primary_contact_email=primary_contact_email,
            countries=countries,
            time_zone=time_zone,
            listed_in_directory=listed_in_directory,
            locale=locale,
            geography_preset_id=geography_preset_id,
            e_invoicing=e_invoicing,
        )

        update_org_profile_input.additional_properties = d
        return update_org_profile_input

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
