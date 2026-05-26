# java.time.Duration 类

## 介绍

`java.time.Duration`类以秒和纳秒为单位对时间量进行建模。可以使用其他基于持续时间的单位（例如分钟和小时）来访问它。

## 类声明

以下是`java.time.Duration`类的声明-

```
public final class Duration
   extends Object
      implements TemporalAmount, Comparable<Duration>, Serializable
```

## 场地

以下是`java.time.Duration`类的字段-

*   `static Duration ZERO` - 持续时间为零的常数。

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`abs()`](/javatime/javatime_duration_abs.htm)返回此持续时间的副本，长度为正。 |
| 2 | [`addTo(Time time)`](/javatime/javatime_duration_addto.htm)将此持续时间添加到指定的时间对象。 |
| 3 | [`between(Time startInclusive, Time endExclusive)`](/javatime/javatime_duration_between.htm)获取表示两个时间对象之间的持续时间的`Duration`。 |
| 4 | [`compareTo(Duration otherDuration)`](/javatime/javatime_duration_compareto.htm)将此持续时间与指定的持续时间进行比较。 |
| 5 | [`dividedBy(long divisor)`](/javatime/javatime_duration_dividedby.htm)返回此持续时间除以指定值的副本。 |
| 6 | [`equals(Object otherDuration)`](/javatime/javatime_duration_equals.htm)检查此持续时间是否等于指定的持续时间。 |
| 7 | [`from(TemporalAmount amount)`](/javatime/javatime_duration_from.htm)从时间量获取`Duration`的实例。 |
| 8 | [`get(TemporalUnit unit)`](/javatime/javatime_duration_get.htm)获取所请求单位的值。 |
| 9 | [`getNano()`](/javatime/javatime_duration_getnano.htm)获取此持续时间内每秒内的纳秒数。 |
| 10 | [`getSeconds()`](/javatime/javatime_duration_getseconds.htm)获取此持续时间的秒数。 |
| 11 | [`List<TemporalUnit> getUnits()`](/javatime/javatime_duration_getunits.htm)获取此持续时间支持的单位集。 |
| 12 | [`hashCode()`](/javatime/javatime_duration_hashcode.htm)此持续时间的哈希码。 |
| 13 | [`isNegative()`](/javatime/javatime_duration_isnegative.htm)检查此持续时间是否为负数，不包括零。 |
| 14 | [`isZero()`](/javatime/javatime_duration_iszero.htm)检查此持续时间是否为零长度。 |
| 15 | [`minus(Duration duration)`](/javatime/javatime_duration_minus.htm)返回此持续时间的副本，并减去指定的持续时间。 |
| 16 | [`minus(long amountToSubtract, TemporalUnit unit)`](/javatime/javatime_duration_minus1.htm)返回此持续时间的副本，并减去指定的持续时间。 |
| 17 | [`minusDays(long daysToSubtract)`](/javatime/javatime_duration_minusdays.htm)返回此持续时间的副本，并减去标准 24 小时天数中的指定持续时间。 |
| 18 | [`minusHours(long hoursToSubtract)`](/javatime/javatime_duration_minushours.htm)返回此持续时间的副本，并减去指定的持续时间（以小时为单位）。 |
| 19 | [`minusMillis(long millisToSubtract)`](/javatime/javatime_duration_minusmillis.htm)返回此持续时间的副本，并减去指定的持续时间（以毫秒为单位）。 |
| 20 | [`minusMinutes(long minutesToSubtract)`](/javatime/javatime_duration_minusminutes.htm)返回此持续时间的副本，并减去指定的持续时间（以分钟为单位）。 |
| 21 | [`minusNanos(long nanosToSubtract)`](/javatime/javatime_duration_minusnanos.htm)返回此持续时间的副本，并减去指定的纳秒持续时间。 |
| 22 | [`minusSeconds(long secondsToSubtract)`](/javatime/javatime_duration_minusseconds.htm)返回此持续时间的副本，并减去指定的持续时间（以秒为单位）。 |
| 23 | [`multipliedBy(long multiplicand)`](/javatime/javatime_duration_multipliedby.htm)返回此持续时间乘以标量的副本。 |
| 24 | [`negated()`](/javatime/javatime_duration_negated.htm)返回此持续时间的副本，其中长度取反。 |
| 25 | [`of(long amount, TemporalUnit unit)`](/javatime/javatime_duration_of.htm)获取表示指定单位金额的`Duration`。 |
| 26 | [`ofDays(long days)`](/javatime/javatime_duration_ofdays.htm)获取表示标准 24 小时天数的`Duration`。 |
| 27 | [`ofHours(long hours)`](/javatime/javatime_duration_ofhours.htm)获取表示标准小时数的`Duration`。 |
| 28 | [`ofMillis(long millis)`](/javatime/javatime_duration_ofmillis.htm)获取表示毫秒数的`Duration`。 |
| 29 | [`ofMinutes(long minutes)`](/javatime/javatime_duration_ofminutes.htm)获取表示标准分钟数的`Duration`。 |
| 30 | [`ofNanos(long nanos)`](/javatime/javatime_duration_ofnanos.htm)获取表示纳秒数的`Duration`。 |
| 31 | [`ofSeconds(long seconds)`](/javatime/javatime_duration_ofseconds.htm)获取表示秒数的`Duration`。 |
| 32 | [`ofSeconds(long seconds, long nanoAdjustment)`](/javatime/javatime_duration_ofseconds1.htm)获取表示秒数的`Duration`和以纳秒为单位的调整。 |
| 33 | [`parse(CharSequence text)`](/javatime/javatime_duration_parse.htm)从文本字符串（例如`PnDTnHnMn.nS`）获取持续时间。 |
| 34 | [`plus(Duration duration)`](/javatime/javatime_duration_plus.htm)返回此持续时间的副本，并添加指定的持续时间。 |
| 35 | [`plus(long amountToAdd, TemporalUnit unit)`](/javatime/javatime_duration_plus1.htm)返回此持续时间的副本，并添加指定的持续时间。 |
| 36 | [`plusDays(long daysToAdd)`](/javatime/javatime_duration_plusdays.htm)返回此持续时间的副本，并添加标准 24 小时天数中的指定持续时间。 |
| 37 | [`plusHours(long hoursToAdd)`](/javatime/javatime_duration_plushours.htm)返回此持续时间的副本，并添加指定的持续时间（以小时为单位）。 |
| 38 | [`plusMillis(long millisToAdd)`](/javatime/javatime_duration_plusmillis.htm)返回此持续时间的副本，并添加指定的持续时间（以毫秒为单位）。 |
| 39 | [`plusMinutes(long minutesToAdd)`](/javatime/javatime_duration_plusminutes.htm)返回此持续时间的副本，并添加指定的持续时间（以分钟为单位）。 |
| 40 | [`plusNanos(long nanosToAdd)`](/javatime/javatime_duration_plusnanos.htm)返回此持续时间的副本，并添加指定的纳秒持续时间。 |
| 41 | [`plusSeconds(long secondsToAdd)`](/javatime/javatime_duration_plusseconds.htm)返回此持续时间的副本，并添加指定的持续时间（以秒为单位）。 |
| 42 | [`subtractFrom(Time time)`](/javatime/javatime_duration_subtractfrom.htm)从指定的时间对象中减去此持续时间。 |
| 43 | [`toDays()`](/javatime/javatime_duration_todays.htm)获取此持续时间的天数。 |
| 44 | [`toHours()`](/javatime/javatime_duration_tohours.htm)获取此持续时间的小时数。 |
| 45 | [`toMillis()`](/javatime/javatime_duration_tomillis.htm)将此持续时间转换为总长度（以毫秒为单位）。 |
| 46 | [`toMinutes()`](/javatime/javatime_duration_tominutes.htm)获取此持续时间的分钟数。 |
| 47 | [`toNanos()`](/javatime/javatime_duration_tonanos.htm)将此持续时间转换为总长度（以纳秒为单位），以`long`表示。 |
| 48 | [`toString()`](/javatime/javatime_duration_tostring.htm)使用基于 ISO-8601 秒的表示形式的此持续时间的字符串表示形式，例如`PT8H6M12.345S`。 |
| 49 | [`withNanos(int nanoOfSecond)`](/javatime/javatime_duration_withnanos.htm)返回具有指定纳秒的该持续时间的副本。 |
| 50 | [`withSeconds(long seconds)`](/javatime/javatime_duration_withseconds.htm)返回具有指定秒数的该持续时间的副本。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.lang.Object`