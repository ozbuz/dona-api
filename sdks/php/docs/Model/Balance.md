# Balance

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**available_uzs** | **int** | Integer soʻm (no decimals). |
**held_uzs** | **int** | Integer soʻm — sales still inside the hold (not yet withdrawable), before the commission and fees taken at release, and any debt recovered then: less than this may reach &#x60;available_uzs&#x60;. |
**expected_uzs** | **int** | Integer soʻm — orders in flight, not yet earned. A forecast, not money: after the commission and fees already known to be taken at release; it can still change. |
**currency** | **string** |  |
**as_of** | **\DateTime** | ISO 8601 with offset (Tashkent &#x60;+05:00&#x60; on output). |

[[Back to Model list]](../../README.md#models) [[Back to API list]](../../README.md#endpoints) [[Back to README]](../../README.md)
