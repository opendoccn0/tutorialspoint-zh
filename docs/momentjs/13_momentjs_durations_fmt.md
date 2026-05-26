# MomentJS - 持续时间

MomentJS 提供了一个称为持续时间的重要功能，它可以处理给定单位的时间长度。在本章中，您将详细了解这一点。

## 可用的方法和持续时间

下表显示了与时刻持续时间一起使用的不同单位的持续时间可用的方法 -

| 方法 | 句法 |
| :--- | :--- |
| [创造](/momentjs/momentjs_creating.htm) | `moment.duration(数字, 字符串)`; `moment.duration(Number)`; `moment.duration(Object)`; `moment.duration(String)`; |
| [克隆](/momentjs/momentjs_clone.htm) | `moment.duration().clone()`; |
| [人性化](/momentjs/momentjs_humanize.htm) | `moment.duration().humanize()`; |
| [毫秒](/momentjs/momentjs_milliseconds.htm) | `moment.duration().milliseconds()`; `moment.duration().asMilliseconds()`; |
| [秒数](/momentjs/momentjs_seconds.htm) | `moment.duration().seconds()`; `moment.duration().asSeconds()`; |
| [分钟](/momentjs/momentjs_minutes.htm) | `moment.duration().minutes()`; `moment.duration().asMinutes()`; |
| [小时](/momentjs/momentjs_hours.htm) | `moment.duration().hours()`; `moment.duration().asHours()`; |
| [天](/momentjs/momentjs_days.htm) | `moment.duration().days()`; `moment.duration().asDays()`; |
| [周数](/momentjs/momentjs_weeks.htm) | `moment.duration().weeks()`; `moment.duration().asWeeks()`; |
| [几个月](/momentjs/momentjs_months.htm) | `moment.duration().months()`; `moment.duration().asMonths()`; |
| `年` | `moment.duration().years()`; `moment.duration().asYears()`; |
| [添加时间](/momentjs/momentjs_add_time.htm) | `moment.duration().add(Number, String)`; `moment.duration().add(Number)`; `moment.duration().add(Duration)`; `moment.duration().add(Object)`; |
| [减去时间](/momentjs/momentjs_subtract_time.htm) | `moment.duration().subtract(Number, String)`; `moment.duration().subtract(Number)`; `moment.duration().subtract(Duration)`; `moment.duration().subtract(Object)`; |
| [将持续时间与 Diff 一起使用](/momentjs/momentjs_using_duration_with_diff.htm) | `var 持续时间 = moment.duration(x.diff(y))` |
| [作为时间单位](/momentjs/momentjs_as_unit_of_time.htm) | `moment.duration().as(String)`; |
| [获取时间单位](/momentjs/momentjs_get_unit_of_time.htm) | `持续时间.get('小时')`; `持续时间.get('分钟')`; `持续时间.get('秒')`; `持续时间.get('毫秒')`; |
| [作为 JSON](/momentjs/momentjs_duration_as_json.htm) | `moment.duration().toJSON()`; |
| [是一个持续时间](/momentjs/momentjs_is_duration.htm) | `moment.isDuration(obj)`; |
| [作为 ISO 8601 字符串](/momentjs/momentjs_duration_as_iso_8601_string.htm) | `moment.duration().toISOString()`; |
| [语言环境](/momentjs/momentjs_locale.htm) | `moment.duration().locale()`; `moment.duration().locale(String)`; |