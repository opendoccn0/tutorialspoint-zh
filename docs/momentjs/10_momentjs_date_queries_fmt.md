# MomentJS - 日期查询

**MomentJS**提供了查询闰年日期/时间、日期比较、日期验证等方法。本章详细讨论它们。

## MomentJS 中查询日期的方法

下表显示了 MomentJS 中可用的方法及其查询日期的语法 -

| 方法 | 句法 |
| :--- | :--- |
| [之前](/momentjs/momentjs_is_before.htm) | `moment().isBefore(Moment|String|Number|Date|Array);` `moment().isBefore(Moment|String|Number|Date|Array, String);` |
| [是一样的](/momentjs/momentjs_is_same.htm) | `moment().isSame(Moment|String|Number|Date|Array);` `moment().isSame(Moment|String|Number|Date|Array, String);` |
| [是之后](/momentjs/momentjs_is_after.htm) | `moment().isAfter(Moment|String|Number|Date|Array);` `moment().isAfter(Moment|String|Number|Date|Array, String);` |
| [相同或之前](/momentjs/momentjs_is_same_or_before.htm) | `moment().isSameOrBefore(Moment|String|Number|Date|Array);` `moment().isSameOrBefore(Moment|String|Number|Date|Array, String);` |
| [相同或之后](/momentjs/momentjs_is_same_or_after.htm) | `moment().isSameOrAfter(Moment|String|Number|Date|Array);` `moment().isSameOrAfter(Moment|String|Number|Date|Array, String);` |
| [在。。。之间](/momentjs/momentjs_is_between.htm) | `moment().isBetween(moment, moment);` `moment().isBetween(moment, moment, string);` |
| [是夏令时吗](/momentjs/momentjs_is_daylight_saving_time.htm) | `moment().isDST();` |
| [是闰年](/momentjs/momentjs_is_leap_year.htm) | `moment().isLeapYear();` |
| [是一个时刻](/momentjs/momentjs_is_moment.htm) | `moment.isMoment(obj);` |
| [是一个日期](/momentjs/momentjs_is_date.htm) | `moment.isDate(obj);` |