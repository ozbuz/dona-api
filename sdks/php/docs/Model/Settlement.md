# Settlement

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** |  |
**txn_id** | **string** |  |
**direction** | **string** | Known values (open set — tolerate new ones): &#x60;credit&#x60;, &#x60;debit&#x60;. |
**amount_uzs** | **int** | Integer soʻm (no decimals). |
**signed_amount_uzs** | **int** |  |
**order_id** | **string** |  |
**memo** | **string** |  |
**account** | **string** | Which of the shop&#39;s money the line moved. Known values (open set — tolerate new ones): &#x60;available&#x60;, &#x60;held&#x60;, &#x60;other&#x60;. |
**created_at** | **\DateTime** | ISO 8601 with offset (Tashkent &#x60;+05:00&#x60; on output). |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
