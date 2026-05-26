# `java.time.LocalTime` 类

## 介绍

`java.time.LocalTime`类表示 ISO-8601 日历系统中没有时区的时间，例如 10:15:30。

## 类声明

以下是`java.time.LocalTime`类的声明：

```java
public final class LocalTime
   extends Object
      implements Temporal, TemporalAdjuster, Comparable<LocalDate>, Serializable
```

## 字段

以下是`java.time.LocalTime`类的字段：

*   `static LocalTime MAX` - 支持的最大 `LocalTime`，'23:59:59.999999999'。
*   `static LocalTime MIN` - 支持的最小本地时间“00:00”。
*   `static LocalTime MIDNIGHT` - 一天开始时的午夜时间“00:00”。
*   `static LocalTime NOON` - 中午的时间，“12:00”。

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`Temporal adjustInto(Temporal temporal)`](/javatime/javatime_localtime_adjustinto.htm) 调整指定的时间对象，使其具有与该对象相同的日期和时间。 |
| 2 | [`LocalDateTime atDate(LocalDate date)`](/javatime/javatime_localtime_atdate.htm) 将此时间与日期组合起来创建 `LocalDateTime`。 |
| 3 | [`OffsetDateTime atOffset(ZoneOffset offset)`](/javatime/javatime_localtime_atoffset.htm) 将此时间与偏移时间相结合以创建 `OffsetDateTime`。 |
| 4 | [`int compareTo(LocalTime other)`](/javatime/javatime_localtime_compareto.htm) 将此时间与另一个时间进行比较。 |
| 5 | [`boolean equals(Object obj)`](/javatime/javatime_localtime_equals.htm) 检查此时间是否等于另一个时间。 |
| 6 | [`String format(DateTimeFormatter formatter)`](/javatime/javatime_localtime_format.htm) 这次使用指定的格式化程序进行格式化。 |
| 7 | [`static LocalTime from(TemporalAccessor temporal)`](/javatime/javatime_localtime_from.htm) 从时间对象获取 `LocalTime` 的实例。 |
| 8 | [`int get(TemporalField field)`](/javatime/javatime_localtime_get.htm) 获取此时指定字段的 `int` 值。 |
| 9 | [`int getHour()`](/javatime/javatime_localtime_gethour.htm) 获取一天中的小时字段。 |
| 10 | [`long getLong(TemporalField field)`](/javatime/javatime_localtime_getlong.htm) 获取从此时起指定字段的长整型值。 |
| 11 | [`int getMinute()`](/javatime/javatime_localtime_getminute.htm) 获取分钟字段。 |
| 12 | [`int getNano()`](/javatime/javatime_localtime_getnano.htm) 获取纳秒级字段。 |
| 13 | [`int getSecond()`](/javatime/javatime_localtime_getsecond.htm) 获取第二分钟字段。 |
| 14 | [`int hashCode()`](/javatime/javatime_localtime_hashcode.htm) 这次的哈希码。 |
| 15 | [`boolean isAfter(LocalTime other)`](/javatime/javatime_localtime_isafter.htm) 检查该时间是否晚于指定时间。 |
| 16 | [`boolean isBefore(LocalTime other)`](/javatime/javatime_localtime_isbefore.htm) 检查该时间是否早于指定时间。 |
| 17 | [`boolean isSupported(TemporalField field)`](/javatime/javatime_localtime_issupported.htm) 检查指定字段是否受支持。 |
| 18 | [`boolean isSupported(TemporalUnit unit)`](/javatime/javatime_localtime_issupported1.htm) 检查指定的单位是否受支持。 |
| 19 | [`LocalTime minus(long amountToSubtract, TemporalUnit unit)`](/javatime/javatime_localtime_minus.htm) 返回该时间的副本并减去指定的量。 |
| 20 | [`LocalTime minus(TemporalAmount amountToSubtract)`](/javatime/javatime_localtime_minus1.htm) 返回该时间的副本并减去指定的量。 |
| 21 | [`LocalTime minusHours(long hoursToSubtract)`](/javatime/javatime_localtime_minushours.htm) 返回此 `LocalTime` 的副本，并减去指定的小时数。 |
| 22 | [`LocalTime minusMinutes(long minutesToSubtract)`](/javatime/javatime_localtime_minusminutes.htm) 返回此 `LocalTime` 的副本，并减去指定的分钟数。 |
| 23 | [`LocalTime minusNanos(long nanos)`](/javatime/javatime_localtime_minusnanos.htm) 返回此 `LocalTime` 的副本，并减去指定的纳秒数。 |
| 24 | [`LocalTime minusSeconds(long secondsToSubtract)`](/javatime/javatime_localtime_minusseconds.htm) 返回此 `LocalTime` 的副本，并减去指定的秒数。 |
| 25 | [`static LocalTime now()`](/javatime/javatime_localtime_now.htm) 从默认时区的系统时钟获取当前时间。 |
| 26 | [`static LocalTime now(Clock clock)`](/javatime/javatime_localtime_now1.htm) 从指定时钟获取当前时间。 |
| 27 | [`static LocalTime now(ZoneId zone)`](/javatime/javatime_localtime_now2.htm) 从系统时钟获取指定时区的当前时间。 |
| 28 | [`static LocalTime of(int hour, int minute)`](/javatime/javatime_localtime_of.htm) 从小时和分钟获取 `LocalTime` 的实例。 |
| 29 | [`static LocalTime of(int hour, int minute, int second)`](/javatime/javatime_localtime_of1.htm) 从小时、分钟和秒中获取 `LocalTime` 的实例。 |
| 30 | [`static LocalTime of(int hour, int minute, int second, int nanoOfSecond)`](/javatime/javatime_localtime_of2.htm) 从小时、分钟、秒和纳秒获取 `LocalTime` 的实例。 |
| 31 | [`static LocalTime ofNanoOfDay(long nanoOfDay)`](/javatime/javatime_localtime_ofnanoofday.htm) 从纳秒级的值获取 `LocalTime` 的实例。 |
| 32 | [`static LocalTime ofSecondOfDay(long secondOfDay)`](/javatime/javatime_localtime_ofsecondofday.htm) 从第二天的值获取 `LocalTime` 的实例。 |
| 33 | [`static LocalTime parse(CharSequence text)`](/javatime/javatime_localtime_parse.htm) 从文本字符串（例如 2007-12-03T10:15:30）获取 `LocalTime` 的实例。 |
| 34 | [`static LocalTime parse(CharSequence text, DateTimeFormatter formatter)`](/javatime/javatime_localtime_parse1.htm) 使用特定格式化程序从文本字符串获取 `LocalTime` 的实例。 |
| 35 | [`LocalTime plus(long amountToAdd, TemporalUnit unit)`](/javatime/javatime_localtime_plus.htm) 返回此时间的副本，并添加指定的金额。 |
| 36 | [`LocalTime plus(TemporalAmount amountToAdd)`](/javatime/javatime_localtime_plus1.htm) 返回此时间的副本，并添加指定的金额。 |
| 37 | [`LocalTime plusHours(long hoursToAdd)`](/javatime/javatime_localtime_plushours.htm) 返回此 `LocalTime` 的副本，并添加指定的小时数。 |
| 38 | [`LocalTime plusMinutes(long minutesToAdd)`](/javatime/javatime_localtime_plusminutes.htm) 返回此 `LocalTime` 的副本，并添加指定的分钟数。 |
| 39 | [`LocalTime plusNanos(long nanos)`](/javatime/javatime_localtime_plusnanos.htm) 返回此 `LocalTime` 的副本，并添加指定的纳秒数。 |
| 40 | [`LocalTime plusSeconds(long secondsToAdd)`](/javatime/javatime_localtime_plusseconds.htm) 返回此 `LocalTime` 的副本，并添加指定的秒数。 |
| 41 | [`<R> R query(TemporalQuery<R> query)`](/javatime/javatime_localtime_query.htm) 这次使用指定的查询进行查询。 |
| 42 | [`ValueRange range(TemporalField field)`](/javatime/javatime_localtime_range.htm) 获取指定字段的有效值范围。 |
| 43 | [`long toNanoOfDay()`](/javatime/javatime_localtime_tonanoofday.htm) 以纳秒为单位提取时间，从 0 到 24 * 60 * 60 * 1,000,000,000 - 1。 |
| 44 | [`int toSecondOfDay()`](/javatime/javatime_localtime_tosecondofday.htm) 以一天中的秒数形式提取时间，范围为 0 到 24 * 60 * 60 - 1。 |
| 45 | [`String toString()`](/javatime/javatime_localtime_tostring.htm) 将此日期输出为字符串，例如 10:15。 |
| 46 | [`LocalTime truncatedTo(TemporalUnit unit)`](/javatime/javatime_localtime_truncatedto.htm) 返回此 `LocalTime` 的副本，其中时间被截断。 |
| 47 | [`long until(Temporal endExclusive, TemporalUnit unit)`](/javatime/javatime_localtime_until.htm) 以指定单位计算距另一时间的时间量。 |
| 48 | [`LocalTime with(TemporalAdjuster adjuster)`](/javatime/javatime_localtime_with.htm) 返回此时间的调整后的副本。 |
| 49 | [`LocalTime with(TemporalField field, long newValue)`](/javatime/javatime_localtime_with1.htm) 返回此时间的副本，并将指定字段设置为新值。 |
| 50 | [`LocalTime withHour(int hour)`](/javatime/javatime_localtime_withhour.htm) 返回此 `LocalTime` 的副本，其中更改了一天中的小时。 |
| 51 | [`LocalTime withMinute(int minute)`](/javatime/javatime_localtime_withminute.htm) 返回此 `LocalTime` 的副本，并更改小时的分钟数。 |
| 52 | [`LocalTime withNano(int nanoOfSecond)`](/javatime/javatime_localtime_withnano.htm) 返回此 `LocalTime` 的副本，其中纳秒发生变化。 |
| 53 | [`LocalTime withSecond(int second)`](/javatime/javatime_localtime_withsecond.htm) 返回此 `LocalTime` 的副本，并更改分钟秒数。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.Object`