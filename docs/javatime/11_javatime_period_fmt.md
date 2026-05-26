# java.time.Period 类

## 介绍

`java.time.Period`类以年、月和日为单位对时间量进行建模。

## 类声明

以下是`java.time.Period`类的声明-

```
public final class Period
   extends Object
      implements ChronoPeriod, Serializable
```

## 场地

以下是`Java.time.Period`类的字段-

*   `static period ZERO` - 零周期的常数。

## 类方法

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`时间 addTo(时间 时间)`](/javatime/javatime_period_addto.htm)将此期间添加到指定的时间对象。 |
| 2 | [`静态周期（LocalDate startInclusive、LocalDate endExclusive）`](/javatime/javatime_period_between.htm)获取一个由两个日期之间的年数、月数和天数组成的期间。 |
| 3 | [`布尔等于（对象 otherPeriod）`](/javatime/javatime_period_equals.htm)检查此期间是否等于指定的期间。 |
| 4 | [`静态持续时间（TemporalAmount amount）`](/javatime/javatime_period_from.htm)从时间量获取 period 的实例。 |
| 5 | [`long get(TemporalUnit 单位)`](/javatime/javatime_period_get.htm)获取所请求单位的值。 |
| 6 | [`IsoChronology getChronology()`](/javatime/javatime_period_getchronology.htm)获取该时期的年表，即 ISO 日历系统。 |
| 7 | [`int getDays()`](/javatime/javatime_period_getdays.htm)获取该时间段的天数。 |
| 8 | [`int getMonths()`](/javatime/javatime_period_getmonths.htm)获取此期间的月份数。 |
| 9 | [`List<TemporalUnit> getUnits()`](/javatime/javatime_period_getunits.htm)获取此期间支持的单位集。 |
| 10 | [`int 哈希码()`](/javatime/javatime_period_hashcode.htm)该期间的哈希码。 |
| 11 | [`布尔值 isNegative()`](/javatime/javatime_period_isnegative.htm)检查此期间是否为负数（不包括零）。 |
| 12 | [`布尔值 isZero()`](/javatime/javatime_period_iszero.htm)检查此期间的长度是否为零。 |
| 13 | [`期间减去(TemporalAmount amountToSubtract)`](/javatime/javatime_period_minus.htm)返回此期间减去指定期间的副本。 |
| 14 | [`期间减去天数(长天数减去)`](/javatime/javatime_period_minusdays.htm)返回此期间减去指定天数的副本。 |
| 15 | [`期间减月（长月）`](/javatime/javatime_period_minusmonths.htm)返回此期间减去指定月份的副本。 |
| 16 | [`期间减去年（长年）`](/javatime/javatime_period_minusyears.htm)返回此期间减去指定年份的副本。 |
| 17 号 | [`周期乘以（长被乘数）`](/javatime/javatime_period_multipliedby.htm)返回此周期乘以标量的副本。 |
| 18 | [`句号取反()`](/javatime/javatime_period_negated.htm)返回此期间的副本，长度取反。 |
| 19 | [`周期归一化()`](/javatime/javatime_period_normalized.htm)返回此期间的副本，其中年份和月份已标准化。 |
| 20 | [`静态周期（int 年、int 月、int 天）`](/javatime/javatime_period_of.htm)获取表示年数、月数和日数的期间。 |
| 21 | [`静态天数周期（int 天）`](/javatime/javatime_period_ofdays.htm)获取表示天数的期间。 |
| 22 | [`静态月份周期（int 月）`](/javatime/javatime_period_ofmonths.htm)获取代表月份数的期间。 |
| 23 | [`静态周数（int 周）`](/javatime/javatime_period_ofweeks.htm)获取代表周数的期间。 |
| 24 | [`静态年数（int 年）`](/javatime/javatime_period_ofyears.htm)获取代表周数的期间。 |
| 25 | [`静态句点解析（CharSequence 文本）`](/javatime/javatime_period_parse.htm)从文本字符串（例如 `PnYnMnD`）获取句点。 |
| 26 | [`期间加(TemporalAmount amountToAdd)`](/javatime/javatime_period_plus.htm)返回添加了指定期间的此期间的副本。 |
| 27 | [`期间 plusDays(long daysToAdd)`](/javatime/javatime_period_plusdays.htm)返回添加了指定天数的该期间的副本。 |
| 28 | [`期间 plusMonths(长月份ToAdd)`](/javatime/javatime_period_plusmonths.htm)返回添加了指定月份的该期间的副本。 |
| 29 | [`期间 plusYears(长年ToAdd)`](/javatime/javatime_period_plusyears.htm)返回添加了指定年份的该时期的副本。 |
| 30 | [`时间减法（时间时间）`](/javatime/javatime_period_subtractfrom.htm)从指定的时间对象中减去此周期。 |
| 31 | [`字符串转字符串()`](/javatime/javatime_period_tostring.htm)使用基于 ISO-8601 秒的表示形式的此周期的字符串表示形式，例如 `PT8H6M12.345S`。 |
| 32 | [`长totalMonths()`](/javatime/javatime_period_tototalmonths.htm)获取此期间的总月数。 |
| 33 | [`期间与天数(int days)`](/javatime/javatime_period_withdays.htm)返回具有指定天数的该期间的副本。 |
| 34 | [`期间与月份（int 月）`](/javatime/javatime_period_withmonths.htm)返回此期间的副本以及指定的月份数。 |
| 35 | [`时期与年(intyears)`](/javatime/javatime_period_withyears.htm)返回具有指定年数的该期间的副本。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.lang.Object`