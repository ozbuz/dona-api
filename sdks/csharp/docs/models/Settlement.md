# Dona.Api.Model.Settlement
One line of the shop's money in the wallet. `account` says which money it moved: `available` (the balance the shop can withdraw), `held` (sales still inside the hold) or `other`. A sale normally enters `held` first and reaches `available` when the hold ends: `escrow_hold` and `escrow_release` are moves into and out of `held`, `sale_income` is what reached `available`. So one sale is several lines: add up `signed_amount_uzs`, never the credit lines. For the available balance alone, read the lines with `account` = `available`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**Id** | **Guid** |  | 
**TxnId** | **Guid** |  | 
**Direction** | **string** | Known values (open set — tolerate new ones): &#x60;credit&#x60;, &#x60;debit&#x60;. | 
**AmountUzs** | **long** | Integer soʻm (no decimals). | 
**SignedAmountUzs** | **long** |  | 
**Memo** | **string** |  | 
**Account** | **string** | Which of the shop&#39;s money the line moved. Known values (open set — tolerate new ones): &#x60;available&#x60;, &#x60;held&#x60;, &#x60;other&#x60;. | 
**CreatedAt** | **DateTimeOffset** | ISO 8601 with offset (Tashkent &#x60;+05:00&#x60; on output). | 
**OrderId** | **Guid** |  | 

[[Back to Model list]](../../README.md#documentation-for-models) [[Back to API list]](../../README.md#documentation-for-api-endpoints) [[Back to README]](../../README.md)

