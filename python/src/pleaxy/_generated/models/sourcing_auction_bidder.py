from typing import Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourcingAuctionBidder")


@_attrs_define
class SourcingAuctionBidder:
    """
    Attributes:
        supplier_key (Union[Unset, str]):
        supplier_name (Union[Unset, str]):
        rank (Union[Unset, float]):
        opening_total (Union[None, Unset, float]):
        total (Union[Unset, float]):
        reduction_pct (Union[None, Unset, float]):
        bids (Union[Unset, float]):
        last_bid_at (Union[Unset, str]):
    """

    supplier_key: Union[Unset, str] = UNSET
    supplier_name: Union[Unset, str] = UNSET
    rank: Union[Unset, float] = UNSET
    opening_total: Union[None, Unset, float] = UNSET
    total: Union[Unset, float] = UNSET
    reduction_pct: Union[None, Unset, float] = UNSET
    bids: Union[Unset, float] = UNSET
    last_bid_at: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        supplier_key = self.supplier_key

        supplier_name = self.supplier_name

        rank = self.rank

        opening_total: Union[None, Unset, float]
        if isinstance(self.opening_total, Unset):
            opening_total = UNSET
        else:
            opening_total = self.opening_total

        total = self.total

        reduction_pct: Union[None, Unset, float]
        if isinstance(self.reduction_pct, Unset):
            reduction_pct = UNSET
        else:
            reduction_pct = self.reduction_pct

        bids = self.bids

        last_bid_at = self.last_bid_at

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_key is not UNSET:
            field_dict["supplierKey"] = supplier_key
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if rank is not UNSET:
            field_dict["rank"] = rank
        if opening_total is not UNSET:
            field_dict["openingTotal"] = opening_total
        if total is not UNSET:
            field_dict["total"] = total
        if reduction_pct is not UNSET:
            field_dict["reductionPct"] = reduction_pct
        if bids is not UNSET:
            field_dict["bids"] = bids
        if last_bid_at is not UNSET:
            field_dict["lastBidAt"] = last_bid_at

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        supplier_key = d.pop("supplierKey", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        rank = d.pop("rank", UNSET)

        def _parse_opening_total(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        opening_total = _parse_opening_total(d.pop("openingTotal", UNSET))

        total = d.pop("total", UNSET)

        def _parse_reduction_pct(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        reduction_pct = _parse_reduction_pct(d.pop("reductionPct", UNSET))

        bids = d.pop("bids", UNSET)

        last_bid_at = d.pop("lastBidAt", UNSET)

        sourcing_auction_bidder = cls(
            supplier_key=supplier_key,
            supplier_name=supplier_name,
            rank=rank,
            opening_total=opening_total,
            total=total,
            reduction_pct=reduction_pct,
            bids=bids,
            last_bid_at=last_bid_at,
        )

        sourcing_auction_bidder.additional_properties = d
        return sourcing_auction_bidder

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
