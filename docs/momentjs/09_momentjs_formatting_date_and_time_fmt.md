# MomentJS - 格式化日期和时间

## 设置日期和时间格式的方法

下表显示了可用方法的列表，这些方法有助于根据需要显示/格式化日期。

| 方法 | 句法 |
| --- | --- |
| [`格式`](/momentjs/momentjs_format.htm) | `moment().format()`; `moment().format(String)`; |
| [`从现在开始的时间`](/momentjs/momentjs_time_from_now.htm) | `moment().fromNow()`; `moment().fromNow(Boolean)`; |
| [`从 X 开始的时间`](/momentjs/momentjs_time_from_x.htm) | `moment().from(Moment|String|Number|Date|Array)`; |
| [`到现在的时间`](/momentjs/momentjs_time_to_now.htm) | `moment().toNow()`; `moment().toNow(Boolean)`; |
| [`到X的时间`](/momentjs/momentjs_time_to_x.htm) | `moment().to(Moment|String|Number|Date|Array)`; `moment().to(Moment|String|Number|Date|Array, Boolean)`; |
| [`日历时间`](/momentjs/momentjs_calendar_time.htm) | `moment().calendar()`; `moment().calendar(referenceTime)`; `moment().calendar(referenceTime, formats)`; |
| [`不同之处`](/momentjs/momentjs_difference.htm) | `moment().diff(Moment|String|Number|Date|Array)`; `moment().diff(Moment|String|Number|Date|Array, String)`; `moment().diff(Moment|String|Number|Date|Array, String, Boolean)`; |
| [`Unix 时间戳（毫秒）`](/momentjs/momentjs_unix_timestampmilliseconds.htm) | `moment().valueOf()`; `+moment()`; |
| [`Unix 时间戳（秒）`](/momentjs/momentjs_unix_timestampseconds.htm) | `moment().unix()`; |
| [`一个月中的天数`](/momentjs/momentjs_days_in_month.htm) | `moment().daysInMonth()`; |
| [`作为 JavaScript 日期`](/momentjs/momentjs_as_javascript_date.htm) | `moment().toDate()`; |
| [`作为数组`](/momentjs/momentjs_as_array.htm) | `moment().toArray()`; |
| [`作为 JSON`](/momentjs/momentjs_as_json.htm) | `moment().toJSON()`; |
| [`作为 ISO 8601 字符串`](/momentjs/momentjs_as_iso_8601_string.htm) | `moment().toISOString()`; `moment().toISOString(keepOffset)`; |
| [`作为对象`](/momentjs/momentjs_as_object.htm) | `moment().toObject()`; |
| [`作为字符串`](/momentjs/momentjs_as_string.htm) | `moment().toString()`; |
| [`检查`](/momentjs/momentjs_inspect.htm) | `moment().inspect()`; |

MomentJS 提供了以不同方式显示日期的格式。有一些方法可以告诉给定时刻的时间、当前时刻的时间、两个时刻之间的差异等。它可以以 JSON 格式、数组、对象、字符串等显示日期。

```javascript
if (condVar > someVal) {console.log("xxx")}
```