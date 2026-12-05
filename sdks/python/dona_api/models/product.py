from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dona_removal import DonaRemoval
    from ..models.localized_text import LocalizedText
    from ..models.product_attributes import ProductAttributes
    from ..models.product_hold_type_0 import ProductHoldType0
    from ..models.variant import Variant


T = TypeVar("T", bound="Product")


@_attrs_define
class Product:
    """
    Attributes:
        id (UUID):
        title (LocalizedText): `jsonb {uz,ru,en}`; readers fall back uz → ru → en.
        description (LocalizedText | None):
        status (str): `draft`, `ai_review`, `active`, `hidden` today; tolerate new values.
        category_id (None | UUID):
        brand (None | str):
        seller_sku (None | str):
        barcode (None | str):
        external_id (None | str):
        price_uzs (int): Integer soʻm (no decimals).
        compare_at_uzs (int | None): Must exceed `price_uzs` (0020 CHECK).
        stock (int): Sum over variants when `has_variants`.
        has_variants (bool):
        variants (list[Variant]):
        ikpu (None | str):
        package_code (None | str):
        image_urls (list[str]):
        video_url (None | str):
        attributes (ProductAttributes):
        created_via (str): `manual`, `mass_upload`, `api`, … (products_created_via_check).
        hold (None | ProductHoldType0):
        open_issues (int): Open `listing_issues` + `product_violations`.
        version (str): Opaque (today the full-precision `updated_at`); echo verbatim.
        created_at (datetime.datetime): ISO 8601 with offset (Tashkent `+05:00` on output).
        updated_at (datetime.datetime): ISO 8601 with offset (Tashkent `+05:00` on output).
        weight_kg (float | None | Unset): Weight of ONE unit in kilograms; `null` while unset. Additive (2026-12-05).
        length_cm (float | None | Unset): Length of ONE unit in centimetres; `null` while unset. Additive (2026-12-05).
        width_cm (float | None | Unset): Width of ONE unit in centimetres; `null` while unset. Additive (2026-12-05).
        height_cm (float | None | Unset): Height of ONE unit in centimetres; `null` while unset. Additive (2026-12-05).
        weight_verified_by_dona (bool | Unset): `true` while the weight is exactly what a person at Dona set from an
            order's correction dialog (the weighed parcel) — a PATCH that changes `weight_kg` ends the mark, and the
            delivery fee then follows your number again. Read-only; `false` for every product Dona never corrected. Additive
            (2026-12-05).
        sizes_verified_by_dona (bool | Unset): `true` while the whole box (length, width, height) is exactly what a
            person at Dona measured; changing any side ends the mark. Read-only. Additive (2026-12-05).
        removed_by_dona (DonaRemoval | None | Unset): «Dona tomonidan sotuvdan olindi» — set while Dona keeps the
            product off sale (a moderation ban, an IP notice, a staff removal, an open listing review); null otherwise. A
            seller pause, a sold-out or a draft is never marked. Additive (2026-10-26).
    """

    id: UUID
    title: LocalizedText
    description: LocalizedText | None
    status: str
    category_id: None | UUID
    brand: None | str
    seller_sku: None | str
    barcode: None | str
    external_id: None | str
    price_uzs: int
    compare_at_uzs: int | None
    stock: int
    has_variants: bool
    variants: list[Variant]
    ikpu: None | str
    package_code: None | str
    image_urls: list[str]
    video_url: None | str
    attributes: ProductAttributes
    created_via: str
    hold: None | ProductHoldType0
    open_issues: int
    version: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    weight_kg: float | None | Unset = UNSET
    length_cm: float | None | Unset = UNSET
    width_cm: float | None | Unset = UNSET
    height_cm: float | None | Unset = UNSET
    weight_verified_by_dona: bool | Unset = UNSET
    sizes_verified_by_dona: bool | Unset = UNSET
    removed_by_dona: DonaRemoval | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dona_removal import DonaRemoval  # noqa: PLC0415
        from ..models.localized_text import LocalizedText  # noqa: PLC0415
        from ..models.product_hold_type_0 import ProductHoldType0  # noqa: PLC0415

        id = str(self.id)

        title = self.title.to_dict()

        description: dict[str, Any] | None
        if isinstance(self.description, LocalizedText):
            description = self.description.to_dict()
        else:
            description = self.description

        status = self.status

        category_id: None | str
        if isinstance(self.category_id, UUID):
            category_id = str(self.category_id)
        else:
            category_id = self.category_id

        brand: None | str
        brand = self.brand

        seller_sku: None | str
        seller_sku = self.seller_sku

        barcode: None | str
        barcode = self.barcode

        external_id: None | str
        external_id = self.external_id

        price_uzs = self.price_uzs

        compare_at_uzs: int | None
        compare_at_uzs = self.compare_at_uzs

        stock = self.stock

        has_variants = self.has_variants

        variants = []
        for variants_item_data in self.variants:
            variants_item = variants_item_data.to_dict()
            variants.append(variants_item)

        ikpu: None | str
        ikpu = self.ikpu

        package_code: None | str
        package_code = self.package_code

        image_urls = self.image_urls

        video_url: None | str
        video_url = self.video_url

        attributes = self.attributes.to_dict()

        created_via = self.created_via

        hold: dict[str, Any] | None
        if isinstance(self.hold, ProductHoldType0):
            hold = self.hold.to_dict()
        else:
            hold = self.hold

        open_issues = self.open_issues

        version = self.version

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        weight_kg: float | None | Unset
        if isinstance(self.weight_kg, Unset):
            weight_kg = UNSET
        else:
            weight_kg = self.weight_kg

        length_cm: float | None | Unset
        if isinstance(self.length_cm, Unset):
            length_cm = UNSET
        else:
            length_cm = self.length_cm

        width_cm: float | None | Unset
        if isinstance(self.width_cm, Unset):
            width_cm = UNSET
        else:
            width_cm = self.width_cm

        height_cm: float | None | Unset
        if isinstance(self.height_cm, Unset):
            height_cm = UNSET
        else:
            height_cm = self.height_cm

        weight_verified_by_dona = self.weight_verified_by_dona

        sizes_verified_by_dona = self.sizes_verified_by_dona

        removed_by_dona: dict[str, Any] | None | Unset
        if isinstance(self.removed_by_dona, Unset):
            removed_by_dona = UNSET
        elif isinstance(self.removed_by_dona, DonaRemoval):
            removed_by_dona = self.removed_by_dona.to_dict()
        else:
            removed_by_dona = self.removed_by_dona

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "description": description,
                "status": status,
                "category_id": category_id,
                "brand": brand,
                "seller_sku": seller_sku,
                "barcode": barcode,
                "external_id": external_id,
                "price_uzs": price_uzs,
                "compare_at_uzs": compare_at_uzs,
                "stock": stock,
                "has_variants": has_variants,
                "variants": variants,
                "ikpu": ikpu,
                "package_code": package_code,
                "image_urls": image_urls,
                "video_url": video_url,
                "attributes": attributes,
                "created_via": created_via,
                "hold": hold,
                "open_issues": open_issues,
                "version": version,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if weight_kg is not UNSET:
            field_dict["weight_kg"] = weight_kg
        if length_cm is not UNSET:
            field_dict["length_cm"] = length_cm
        if width_cm is not UNSET:
            field_dict["width_cm"] = width_cm
        if height_cm is not UNSET:
            field_dict["height_cm"] = height_cm
        if weight_verified_by_dona is not UNSET:
            field_dict["weight_verified_by_dona"] = weight_verified_by_dona
        if sizes_verified_by_dona is not UNSET:
            field_dict["sizes_verified_by_dona"] = sizes_verified_by_dona
        if removed_by_dona is not UNSET:
            field_dict["removed_by_dona"] = removed_by_dona

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dona_removal import DonaRemoval  # noqa: PLC0415
        from ..models.localized_text import LocalizedText  # noqa: PLC0415
        from ..models.product_attributes import ProductAttributes  # noqa: PLC0415
        from ..models.product_hold_type_0 import ProductHoldType0  # noqa: PLC0415
        from ..models.variant import Variant  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = LocalizedText.from_dict(d.pop("title"))

        def _parse_description(data: object) -> LocalizedText | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                description_type_0 = LocalizedText.from_dict(data)

                return description_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LocalizedText | None, data)

        description = _parse_description(d.pop("description"))

        status = d.pop("status")

        def _parse_category_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_id_type_0 = UUID(data)

                return category_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        category_id = _parse_category_id(d.pop("category_id"))

        def _parse_brand(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        brand = _parse_brand(d.pop("brand"))

        def _parse_seller_sku(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        seller_sku = _parse_seller_sku(d.pop("seller_sku"))

        def _parse_barcode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        barcode = _parse_barcode(d.pop("barcode"))

        def _parse_external_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_id = _parse_external_id(d.pop("external_id"))

        price_uzs = d.pop("price_uzs")

        def _parse_compare_at_uzs(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        compare_at_uzs = _parse_compare_at_uzs(d.pop("compare_at_uzs"))

        stock = d.pop("stock")

        has_variants = d.pop("has_variants")

        variants = []
        _variants = d.pop("variants")
        for variants_item_data in _variants:
            variants_item = Variant.from_dict(variants_item_data)

            variants.append(variants_item)

        def _parse_ikpu(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ikpu = _parse_ikpu(d.pop("ikpu"))

        def _parse_package_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_code = _parse_package_code(d.pop("package_code"))

        image_urls = cast(list[str], d.pop("image_urls"))

        def _parse_video_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        video_url = _parse_video_url(d.pop("video_url"))

        attributes = ProductAttributes.from_dict(d.pop("attributes"))

        created_via = d.pop("created_via")

        def _parse_hold(data: object) -> None | ProductHoldType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                hold_type_0 = ProductHoldType0.from_dict(data)

                return hold_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductHoldType0, data)

        hold = _parse_hold(d.pop("hold"))

        open_issues = d.pop("open_issues")

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_weight_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        weight_kg = _parse_weight_kg(d.pop("weight_kg", UNSET))

        def _parse_length_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        length_cm = _parse_length_cm(d.pop("length_cm", UNSET))

        def _parse_width_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        width_cm = _parse_width_cm(d.pop("width_cm", UNSET))

        def _parse_height_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        height_cm = _parse_height_cm(d.pop("height_cm", UNSET))

        weight_verified_by_dona = d.pop("weight_verified_by_dona", UNSET)

        sizes_verified_by_dona = d.pop("sizes_verified_by_dona", UNSET)

        def _parse_removed_by_dona(data: object) -> DonaRemoval | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                removed_by_dona_type_0 = DonaRemoval.from_dict(data)

                return removed_by_dona_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DonaRemoval | None | Unset, data)

        removed_by_dona = _parse_removed_by_dona(d.pop("removed_by_dona", UNSET))

        product = cls(
            id=id,
            title=title,
            description=description,
            status=status,
            category_id=category_id,
            brand=brand,
            seller_sku=seller_sku,
            barcode=barcode,
            external_id=external_id,
            price_uzs=price_uzs,
            compare_at_uzs=compare_at_uzs,
            stock=stock,
            has_variants=has_variants,
            variants=variants,
            ikpu=ikpu,
            package_code=package_code,
            image_urls=image_urls,
            video_url=video_url,
            attributes=attributes,
            created_via=created_via,
            hold=hold,
            open_issues=open_issues,
            version=version,
            created_at=created_at,
            updated_at=updated_at,
            weight_kg=weight_kg,
            length_cm=length_cm,
            width_cm=width_cm,
            height_cm=height_cm,
            weight_verified_by_dona=weight_verified_by_dona,
            sizes_verified_by_dona=sizes_verified_by_dona,
            removed_by_dona=removed_by_dona,
        )

        product.additional_properties = d
        return product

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
