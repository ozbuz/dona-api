# Dona.Api.Model.ProductCreatedHold

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Reason** | **string** | &#x60;shop_not_activated&#x60; · a category requirement · &#x60;unfulfilled_order&#x60; (a fulfilment hold keeps it off sale: the write succeeded; release at &#x60;ack_url&#x60;) · &#x60;over_size_limit&#x60; / &#x60;own_delivery_required&#x60; (the delivery wall took it off sale: the write succeeded; correct the weight or sizes — a unit side over 120 cm or over 50 kg is not carried, an oversize unit needs own delivery). | 
**AckUrl** | **string** | With &#x60;reason&#x3D;unfulfilled_order&#x60; only: the seller portal page that releases the product (&#x60;https://seller.dona.uz/products/{id}?release&#x3D;1&#x60;). The API never releases a fulfilment hold — the seller acknowledges in the portal or the app. | [optional] 
**Since** | **DateTimeOffset** | On a product read, with &#x60;reason&#x3D;unfulfilled_order&#x60; / &#x60;over_size_limit&#x60; / &#x60;own_delivery_required&#x60;: when the hold began (ISO 8601, Tashkent &#x60;+05:00&#x60;). | [optional] 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

