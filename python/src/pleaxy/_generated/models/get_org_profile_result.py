from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_org_profile_result_locale import (
    GetOrgProfileResultLocale,
    check_get_org_profile_result_locale,
)
from ..models.get_org_profile_result_role import (
    GetOrgProfileResultRole,
    check_get_org_profile_result_role,
)
from ..models.get_org_profile_result_setup_goal import (
    GetOrgProfileResultSetupGoal,
    check_get_org_profile_result_setup_goal,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.e_invoicing_profile_settings import EInvoicingProfileSettings
    from ..models.geography import Geography
    from ..models.postal_address import PostalAddress
    from ..models.profile_images import ProfileImages
    from ..models.same_domain_acknowledgement import SameDomainAcknowledgement


T = TypeVar("T", bound="GetOrgProfileResult")


@_attrs_define
class GetOrgProfileResult:
    """
    Attributes:
        id (str):
        images (ProfileImages | Unset):
        role (GetOrgProfileResultRole | Unset):
        region_id (str | Unset):
        region_name (str | Unset):
        company_name (str | Unset):
        billing_email (str | Unset):
        billing_address (str | Unset):
        billing_address_parts (PostalAddress | Unset):
        billing_address_legacy_text (str | Unset):
        billing_address_needs_review (bool | Unset):
        tax_id (str | Unset):
        currency (str | Unset):
        other_currencies (list[str] | Unset):
        payment_currencies (list[str] | Unset):
        fx_warning_pct (float | Unset):
        countries (list[str] | Unset):
        geography (Geography | Unset):
        time_zone (str | Unset):
        locale (GetOrgProfileResultLocale | Unset):
        primary_contact_name (str | Unset):
        primary_contact_email (str | Unset):
        created_at (str | Unset):
        same_domain_acknowledged (SameDomainAcknowledgement | Unset):
        verified (bool | Unset):
        listed_in_directory (bool | Unset):
        directory_id (str | Unset):
        sells_categories (list[str] | Unset):
        sells_segments (list[str] | Unset):
        sponsored_until (str | Unset):
        sponsored_contract (str | Unset):
        setup_goal (GetOrgProfileResultSetupGoal | Unset):
        e_invoicing (EInvoicingProfileSettings | Unset):
    """

    id: str
    images: ProfileImages | Unset = UNSET
    role: GetOrgProfileResultRole | Unset = UNSET
    region_id: str | Unset = UNSET
    region_name: str | Unset = UNSET
    company_name: str | Unset = UNSET
    billing_email: str | Unset = UNSET
    billing_address: str | Unset = UNSET
    billing_address_parts: PostalAddress | Unset = UNSET
    billing_address_legacy_text: str | Unset = UNSET
    billing_address_needs_review: bool | Unset = UNSET
    tax_id: str | Unset = UNSET
    currency: str | Unset = UNSET
    other_currencies: list[str] | Unset = UNSET
    payment_currencies: list[str] | Unset = UNSET
    fx_warning_pct: float | Unset = UNSET
    countries: list[str] | Unset = UNSET
    geography: Geography | Unset = UNSET
    time_zone: str | Unset = UNSET
    locale: GetOrgProfileResultLocale | Unset = UNSET
    primary_contact_name: str | Unset = UNSET
    primary_contact_email: str | Unset = UNSET
    created_at: str | Unset = UNSET
    same_domain_acknowledged: SameDomainAcknowledgement | Unset = UNSET
    verified: bool | Unset = UNSET
    listed_in_directory: bool | Unset = UNSET
    directory_id: str | Unset = UNSET
    sells_categories: list[str] | Unset = UNSET
    sells_segments: list[str] | Unset = UNSET
    sponsored_until: str | Unset = UNSET
    sponsored_contract: str | Unset = UNSET
    setup_goal: GetOrgProfileResultSetupGoal | Unset = UNSET
    e_invoicing: EInvoicingProfileSettings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        images: dict[str, Any] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = self.images.to_dict()

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        region_id = self.region_id

        region_name = self.region_name

        company_name = self.company_name

        billing_email = self.billing_email

        billing_address = self.billing_address

        billing_address_parts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing_address_parts, Unset):
            billing_address_parts = self.billing_address_parts.to_dict()

        billing_address_legacy_text = self.billing_address_legacy_text

        billing_address_needs_review = self.billing_address_needs_review

        tax_id = self.tax_id

        currency = self.currency

        other_currencies: list[str] | Unset = UNSET
        if not isinstance(self.other_currencies, Unset):
            other_currencies = self.other_currencies

        payment_currencies: list[str] | Unset = UNSET
        if not isinstance(self.payment_currencies, Unset):
            payment_currencies = self.payment_currencies

        fx_warning_pct = self.fx_warning_pct

        countries: list[str] | Unset = UNSET
        if not isinstance(self.countries, Unset):
            countries = self.countries

        geography: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geography, Unset):
            geography = self.geography.to_dict()

        time_zone = self.time_zone

        locale: str | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale

        primary_contact_name = self.primary_contact_name

        primary_contact_email = self.primary_contact_email

        created_at = self.created_at

        same_domain_acknowledged: dict[str, Any] | Unset = UNSET
        if not isinstance(self.same_domain_acknowledged, Unset):
            same_domain_acknowledged = self.same_domain_acknowledged.to_dict()

        verified = self.verified

        listed_in_directory = self.listed_in_directory

        directory_id = self.directory_id

        sells_categories: list[str] | Unset = UNSET
        if not isinstance(self.sells_categories, Unset):
            sells_categories = self.sells_categories

        sells_segments: list[str] | Unset = UNSET
        if not isinstance(self.sells_segments, Unset):
            sells_segments = self.sells_segments

        sponsored_until = self.sponsored_until

        sponsored_contract = self.sponsored_contract

        setup_goal: str | Unset = UNSET
        if not isinstance(self.setup_goal, Unset):
            setup_goal = self.setup_goal

        e_invoicing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.e_invoicing, Unset):
            e_invoicing = self.e_invoicing.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if images is not UNSET:
            field_dict["images"] = images
        if role is not UNSET:
            field_dict["role"] = role
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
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
        if billing_address_legacy_text is not UNSET:
            field_dict["billingAddressLegacyText"] = billing_address_legacy_text
        if billing_address_needs_review is not UNSET:
            field_dict["billingAddressNeedsReview"] = billing_address_needs_review
        if tax_id is not UNSET:
            field_dict["taxId"] = tax_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if other_currencies is not UNSET:
            field_dict["otherCurrencies"] = other_currencies
        if payment_currencies is not UNSET:
            field_dict["paymentCurrencies"] = payment_currencies
        if fx_warning_pct is not UNSET:
            field_dict["fxWarningPct"] = fx_warning_pct
        if countries is not UNSET:
            field_dict["countries"] = countries
        if geography is not UNSET:
            field_dict["geography"] = geography
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if locale is not UNSET:
            field_dict["locale"] = locale
        if primary_contact_name is not UNSET:
            field_dict["primaryContactName"] = primary_contact_name
        if primary_contact_email is not UNSET:
            field_dict["primaryContactEmail"] = primary_contact_email
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if same_domain_acknowledged is not UNSET:
            field_dict["sameDomainAcknowledged"] = same_domain_acknowledged
        if verified is not UNSET:
            field_dict["verified"] = verified
        if listed_in_directory is not UNSET:
            field_dict["listedInDirectory"] = listed_in_directory
        if directory_id is not UNSET:
            field_dict["directoryId"] = directory_id
        if sells_categories is not UNSET:
            field_dict["sellsCategories"] = sells_categories
        if sells_segments is not UNSET:
            field_dict["sellsSegments"] = sells_segments
        if sponsored_until is not UNSET:
            field_dict["sponsoredUntil"] = sponsored_until
        if sponsored_contract is not UNSET:
            field_dict["sponsoredContract"] = sponsored_contract
        if setup_goal is not UNSET:
            field_dict["setupGoal"] = setup_goal
        if e_invoicing is not UNSET:
            field_dict["eInvoicing"] = e_invoicing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.e_invoicing_profile_settings import EInvoicingProfileSettings
        from ..models.geography import Geography
        from ..models.postal_address import PostalAddress
        from ..models.profile_images import ProfileImages
        from ..models.same_domain_acknowledgement import SameDomainAcknowledgement

        d = dict(src_dict)
        id = d.pop("id")

        _images = d.pop("images", UNSET)
        images: ProfileImages | Unset
        if isinstance(_images, Unset):
            images = UNSET
        else:
            images = ProfileImages.from_dict(_images)

        _role = d.pop("role", UNSET)
        role: GetOrgProfileResultRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_get_org_profile_result_role(_role)

        region_id = d.pop("regionId", UNSET)

        region_name = d.pop("regionName", UNSET)

        company_name = d.pop("companyName", UNSET)

        billing_email = d.pop("billingEmail", UNSET)

        billing_address = d.pop("billingAddress", UNSET)

        _billing_address_parts = d.pop("billingAddressParts", UNSET)
        billing_address_parts: PostalAddress | Unset
        if isinstance(_billing_address_parts, Unset):
            billing_address_parts = UNSET
        else:
            billing_address_parts = PostalAddress.from_dict(_billing_address_parts)

        billing_address_legacy_text = d.pop("billingAddressLegacyText", UNSET)

        billing_address_needs_review = d.pop("billingAddressNeedsReview", UNSET)

        tax_id = d.pop("taxId", UNSET)

        currency = d.pop("currency", UNSET)

        other_currencies = cast(list[str], d.pop("otherCurrencies", UNSET))

        payment_currencies = cast(list[str], d.pop("paymentCurrencies", UNSET))

        fx_warning_pct = d.pop("fxWarningPct", UNSET)

        countries = cast(list[str], d.pop("countries", UNSET))

        _geography = d.pop("geography", UNSET)
        geography: Geography | Unset
        if isinstance(_geography, Unset):
            geography = UNSET
        else:
            geography = Geography.from_dict(_geography)

        time_zone = d.pop("timeZone", UNSET)

        _locale = d.pop("locale", UNSET)
        locale: GetOrgProfileResultLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = check_get_org_profile_result_locale(_locale)

        primary_contact_name = d.pop("primaryContactName", UNSET)

        primary_contact_email = d.pop("primaryContactEmail", UNSET)

        created_at = d.pop("createdAt", UNSET)

        _same_domain_acknowledged = d.pop("sameDomainAcknowledged", UNSET)
        same_domain_acknowledged: SameDomainAcknowledgement | Unset
        if isinstance(_same_domain_acknowledged, Unset):
            same_domain_acknowledged = UNSET
        else:
            same_domain_acknowledged = SameDomainAcknowledgement.from_dict(
                _same_domain_acknowledged
            )

        verified = d.pop("verified", UNSET)

        listed_in_directory = d.pop("listedInDirectory", UNSET)

        directory_id = d.pop("directoryId", UNSET)

        sells_categories = cast(list[str], d.pop("sellsCategories", UNSET))

        sells_segments = cast(list[str], d.pop("sellsSegments", UNSET))

        sponsored_until = d.pop("sponsoredUntil", UNSET)

        sponsored_contract = d.pop("sponsoredContract", UNSET)

        _setup_goal = d.pop("setupGoal", UNSET)
        setup_goal: GetOrgProfileResultSetupGoal | Unset
        if isinstance(_setup_goal, Unset):
            setup_goal = UNSET
        else:
            setup_goal = check_get_org_profile_result_setup_goal(_setup_goal)

        _e_invoicing = d.pop("eInvoicing", UNSET)
        e_invoicing: EInvoicingProfileSettings | Unset
        if isinstance(_e_invoicing, Unset):
            e_invoicing = UNSET
        else:
            e_invoicing = EInvoicingProfileSettings.from_dict(_e_invoicing)

        get_org_profile_result = cls(
            id=id,
            images=images,
            role=role,
            region_id=region_id,
            region_name=region_name,
            company_name=company_name,
            billing_email=billing_email,
            billing_address=billing_address,
            billing_address_parts=billing_address_parts,
            billing_address_legacy_text=billing_address_legacy_text,
            billing_address_needs_review=billing_address_needs_review,
            tax_id=tax_id,
            currency=currency,
            other_currencies=other_currencies,
            payment_currencies=payment_currencies,
            fx_warning_pct=fx_warning_pct,
            countries=countries,
            geography=geography,
            time_zone=time_zone,
            locale=locale,
            primary_contact_name=primary_contact_name,
            primary_contact_email=primary_contact_email,
            created_at=created_at,
            same_domain_acknowledged=same_domain_acknowledged,
            verified=verified,
            listed_in_directory=listed_in_directory,
            directory_id=directory_id,
            sells_categories=sells_categories,
            sells_segments=sells_segments,
            sponsored_until=sponsored_until,
            sponsored_contract=sponsored_contract,
            setup_goal=setup_goal,
            e_invoicing=e_invoicing,
        )

        get_org_profile_result.additional_properties = d
        return get_org_profile_result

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
