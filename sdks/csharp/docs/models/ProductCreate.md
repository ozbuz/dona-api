# Dona.Api.Model.ProductCreate

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Title** | [**LocalizedText**](LocalizedText.md) |  | 
**SellerSku** | **string** |  | 
**PriceUzs** | **long** |  | 
**Stock** | **int** |  | 
**Description** | [**LocalizedText**](LocalizedText.md) |  | [optional] 
**CategoryId** | **Guid** | Optional. If omitted, Dona AI assigns a category; until then the product has no category. | [optional] 
**Brand** | **string** |  | [optional] 
**Barcode** | **string** |  | [optional] 
**ExternalId** | **string** | Your system&#39;s id, e.g. &#x60;1c:0f2a…&#x60;. | [optional] 
**CompareAtUzs** | **long** |  | [optional] 
**Ikpu** | **string** |  | [optional] 
**PackageCode** | **string** |  | [optional] 
**ImageUrls** | **List&lt;string&gt;** |  | [optional] 
**VideoUrl** | **string** |  | [optional] 
**Attributes** | **Dictionary&lt;string, Object&gt;** |  | [optional] 
**WeightKg** | **decimal** | Weight of ONE unit in kilograms — above 0, at most 3 decimals, under 1000 (the column is numeric(6,3)). It drives the seller delivery fee. Refusals: &#x60;details[].code&#x60; &#x3D; &#x60;invalid_weight&#x60; (zero, negative, more than 3 decimals), &#x60;weight_out_of_range&#x60; (1000 kg or more), &#x60;parcel_required&#x60; (a &#x60;publish&#x60; while &#x60;catalog.require_parcel_for_active&#x60; is on and the product has no weight). &#x60;null&#x60; is &#x60;invalid&#x60; — a weight can be changed, not unset. Additive (2026-12-05). | [optional] 
**LengthCm** | **decimal** | Length of ONE unit in centimetres — above 0, at most 1 decimal (the column keeps 0.1 cm — a second decimal is refused, never rounded), under 100000. Refusals: &#x60;invalid_size&#x60; (zero, negative, more than 1 decimal), &#x60;length_out_of_range&#x60;. The three sides are independent: send any of them. Additive (2026-12-05). | [optional] 
**WidthCm** | **decimal** | Width of ONE unit in centimetres — same rule as &#x60;length_cm&#x60; (&#x60;invalid_size&#x60;, &#x60;width_out_of_range&#x60;). Additive (2026-12-05). | [optional] 
**HeightCm** | **decimal** | Height of ONE unit in centimetres — same rule as &#x60;length_cm&#x60; (&#x60;invalid_size&#x60;, &#x60;height_out_of_range&#x60;). Additive (2026-12-05). | [optional] 
**Variants** | [**List&lt;VariantInput&gt;**](VariantInput.md) |  | [optional] 
**Publish** | **bool** | Ask to publish after create; a pending shop&#39;s product is held until documents approval. | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

