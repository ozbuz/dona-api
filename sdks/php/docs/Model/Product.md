# Product

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** |  |
**title** | [**\Dona\Api\Model\LocalizedText**](LocalizedText.md) |  |
**description** | [**\Dona\Api\Model\LocalizedText**](LocalizedText.md) |  |
**status** | **string** | &#x60;draft&#x60;, &#x60;ai_review&#x60;, &#x60;active&#x60;, &#x60;hidden&#x60; today; tolerate new values. |
**category_id** | **string** |  |
**brand** | **string** |  |
**seller_sku** | **string** |  |
**barcode** | **string** |  |
**external_id** | **string** |  |
**price_uzs** | **int** | Integer soʻm (no decimals). |
**compare_at_uzs** | **int** | Must exceed &#x60;price_uzs&#x60; (0020 CHECK). |
**stock** | **int** | Sum over variants when &#x60;has_variants&#x60;. |
**has_variants** | **bool** |  |
**variants** | [**\Dona\Api\Model\Variant[]**](Variant.md) |  |
**ikpu** | **string** |  |
**package_code** | **string** |  |
**image_urls** | **string[]** |  |
**video_url** | **string** |  |
**weight_kg** | **float** | Weight of ONE unit in kilograms; &#x60;null&#x60; while unset. Additive (2026-12-05). | [optional]
**length_cm** | **float** | Length of ONE unit in centimetres; &#x60;null&#x60; while unset. Additive (2026-12-05). | [optional]
**width_cm** | **float** | Width of ONE unit in centimetres; &#x60;null&#x60; while unset. Additive (2026-12-05). | [optional]
**height_cm** | **float** | Height of ONE unit in centimetres; &#x60;null&#x60; while unset. Additive (2026-12-05). | [optional]
**weight_verified_by_dona** | **bool** | &#x60;true&#x60; while the weight is exactly what a person at Dona set from an order&#39;s correction dialog (the weighed parcel) — a PATCH that changes &#x60;weight_kg&#x60; ends the mark, and the delivery fee then follows your number again. Read-only; &#x60;false&#x60; for every product Dona never corrected. Additive (2026-12-05). | [optional]
**sizes_verified_by_dona** | **bool** | &#x60;true&#x60; while the whole box (length, width, height) is exactly what a person at Dona measured; changing any side ends the mark. Read-only. Additive (2026-12-05). | [optional]
**attributes** | **array<string,mixed>** |  |
**created_via** | **string** | &#x60;manual&#x60;, &#x60;mass_upload&#x60;, &#x60;api&#x60;, … (products_created_via_check). |
**hold** | [**\Dona\Api\Model\ProductHold**](ProductHold.md) |  |
**open_issues** | **int** | Open &#x60;listing_issues&#x60; + &#x60;product_violations&#x60;. |
**removed_by_dona** | [**\Dona\Api\Model\DonaRemoval**](DonaRemoval.md) | «Dona tomonidan sotuvdan olindi» — set while Dona keeps the product off sale (a moderation ban, an IP notice, a staff removal, an open listing review); null otherwise. A seller pause, a sold-out or a draft is never marked. Additive (2026-10-26). | [optional]
**version** | **string** | Opaque (today the full-precision &#x60;updated_at&#x60;); echo verbatim. |
**created_at** | **\DateTime** | ISO 8601 with offset (Tashkent &#x60;+05:00&#x60; on output). |
**updated_at** | **\DateTime** | ISO 8601 with offset (Tashkent &#x60;+05:00&#x60; on output). |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
