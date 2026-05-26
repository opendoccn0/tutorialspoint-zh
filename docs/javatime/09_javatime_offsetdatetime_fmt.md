# java.time.OffsetDateTime 类

## 介绍

`java.time.OffsetDateTime`类表示与 ISO-8601 日历系统中的 UTC/格林威治有偏移的日期时间，例如 `2007-12-03T10:15:30+01:00`。

## 类声明

以下是`java.time.OffsetDateTime`类的声明：

```
public final class OffsetDateTime
   extends Object
      implements Temporal, TemporalAdjuster, Comparable<OffsetDateTime>, Serializable
```

## 场地

以下是`java.time.OffsetDateTime`类的字段：

*   `static OffsetDateTime MAX` - 支持的最大 `OffsetDateTime`，'+999999999-12-31T23:59:59.999999999+18:00'。
*   `static OffsetDateTime MIN` - 支持的最小 `OffsetDateTime`，'-999999999-01-01T00:00:00-18:00'。

## 类方法

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`adjustInto(Temporal 时间)`](/javatime/javatime_offsetdatetime_adjustinto.htm)调整指定的时间对象，使其具有与该对象相同的日期和时间。 |
| 2 | [`atZoneSameInstant(ZoneId 区域)`](/javatime/javatime_offsetdatetime_atzonesameinstant.htm)将此日期时间与时区组合以创建 `ZonedDateTime`，确保结果具有相同的时刻。 |
| 3 | [`atZoneSimilarLocal(ZoneId zone)`](/javatime/javatime_offsetdatetime_atzonesimilarlocal.htm)将此日期时间与时区结合起来创建一个 `ZonedDateTime` ，尝试保持相同的本地日期和时间。 |
| 4 | [`CompareTo(OffsetDateTime 其他)`](/javatime/javatime_offsetdatetime_compareto.htm)将此日期时间与另一个日期时间进行比较。 |
| 5 | [`equals（对象 obj）`](/javatime/javatime_offsetdatetime_equals.htm)检查此日期时间是否等于另一个日期时间。 |
| 6 | [`format（DateTimeFormatter格式化程序）`](/javatime/javatime_offsetdatetime_format.htm)使用指定的格式化程序格式化该日期时间。 |
| 7 | [`from（TemporalAccessor 时间）`](/javatime/javatime_offsetdatetime_from.htm)从时间对象获取 `OffsetDateTime` 的实例。 |
| 8 | [`get(TemporalField 字段)`](/javatime/javatime_offsetdatetime_get.htm)获取此日期时间中指定字段的 `int` 值。 |
| 9 | [`getDayOfMonth()`](/javatime/javatime_offsetdatetime_getdayofmonth.htm)获取月份中的日期字段。 |
| 10 | [`getDayOfWeek()`](/javatime/javatime_offsetdatetime_getdayofweek.htm)获取星期几字段，它是枚举 `DayOfWeek`。 |
| 11 | [`getDayOfYear()`](/javatime/javatime_offsetdatetime_getdayofyear.htm)获取年份字段。 |
| 12 | [`getHour()`](/javatime/javatime_offsetdatetime_gethour.htm)获取一天中的小时字段。 |
| 13 | [`getLong(TemporalField 字段)`](/javatime/javatime_offsetdatetime_getlong.htm)获取此日期时间中指定字段的长整型值。 |
| 14 | [`getMinute()`](/javatime/javatime_offsetdatetime_getminute.htm)获取分钟字段。 |
| 15 | [`getMonth()`](/javatime/javatime_offsetdatetime_getmonth.htm)使用 `Month` 枚举获取年份字段。 |
| 16 | [`getMonthValue()`](/javatime/javatime_offsetdatetime_getmonthvalue.htm)获取从 1 到 12 的月份字段。 |
| 17 | [`getNano()`](/javatime/javatime_offsetdatetime_getnano.htm)获取纳秒级字段。 |
| 18 | [`getOffset()`](/javatime/javatime_offsetdatetime_getoffset.htm)获取区域偏移量，例如“+01:00”。 |
| 19 | [`getSecond()`](/javatime/javatime_offsetdatetime_getsecond.htm)获取第二分钟字段。 |
| 20 | [`getYear()`](/javatime/javatime_offsetdatetime_getyear.htm)获取年份字段。 |
| 21 | [`hashCode()`](/javatime/javatime_offsetdatetime_hashcode.htm)该日期时间的哈希码。 |
| 22 | [`isAfter(OffsetDateTime other)`](/javatime/javatime_offsetdatetime_isafter.htm)检查此日期时间是否晚于指定的日期时间。 |
| 23 | [`isBefore(OffsetDateTime other)`](/javatime/javatime_offsetdatetime_isbefore.htm)检查此日期时间是否早于指定的日期时间。 |
| 24 | [`isEqual(OffsetDateTime other)`](/javatime/javatime_offsetdatetime_isequal.htm)检查此日期时间是否等于指定的日期时间。 |
| 25 | [`isSupported(TemporalField 字段)`](/javatime/javatime_offsetdatetime_issupported.htm)检查指定字段是否受支持。 |
| 26 | [`isSupported(TemporalUnit 单位)`](/javatime/javatime_offsetdatetime_issupported1.htm)检查指定的单位是否受支持。 |
| 27 | [`minus(long amountToSubtract, TemporalUnit 单位)`](/javatime/javatime_offsetdatetime_minus.htm)返回此日期时间的副本并减去指定的金额。 |
| 28 | [`minus(TemporalAmount amountToSubtract)`](/javatime/javatime_offsetdatetime_minus1.htm)返回此日期时间的副本并减去指定的金额。 |
| 29 | [`minusDays(long daysToSubtract)`](/javatime/javatime_offsetdatetime_minusdays.htm)返回此 `OffsetDateTime` 的副本，并减去指定的天数。 |
| 30 | [`minusHours(long hoursToSubtract)`](/javatime/javatime_offsetdatetime_minushours.htm)返回此 `OffsetDateTime` 的副本，并减去指定的小时数。 |
| 31 | [`minusMinutes(长分钟ToSubtract)`](/javatime/javatime_offsetdatetime_minusminutes.htm)返回此 `OffsetDateTime` 的副本，并减去指定的分钟数。 |
| 32 | [`minusMonths(长月数减去)`](/javatime/javatime_offsetdatetime_minusmonths.htm)返回此 `OffsetDateTime` 的副本，并减去指定的月数。 |
| 33 | [`minusNanos(长纳秒)`](/javatime/javatime_offsetdatetime_minusnanos.htm)返回此 `OffsetDateTime` 的副本，并减去指定的纳秒数。 |
| 34 | [`minusSeconds(长秒)`](/javatime/javatime_offsetdatetime_minusseconds.htm)返回此 `OffsetDateTime` 的副本，并减去指定的秒数。 |
| 35 | [`minusWeeks(long weekToSubtract)`](/javatime/javatime_offsetdatetime_minusweeks.htm)返回此 `OffsetDateTime` 的副本，并减去指定的周数。 |
| 36 | [`minusYears(longyearsToSubtract)`](/javatime/javatime_offsetdatetime_minusyears.htm)返回此 `OffsetDateTime` 的副本，并减去指定的年数。 |
| 37 | [`now()`](/javatime/javatime_offsetdatetime_now.htm)从默认时区的系统时钟获取当前日期时间。 |
| 38 | [`now（时钟）`](/javatime/javatime_offsetdatetime_now1.htm)从指定时钟获取当前日期时间。 |
| 39 | [`now（ZoneId 区域）`](/javatime/javatime_offsetdatetime_now2.htm)从指定时区的系统时钟获取当前日期时间。 |
| 40 | [`of(int 年、int 月、int dayOfMonth、int 小时、int 分钟、int 秒、int nanoOfSecond、ZoneOffset 偏移量)`](/javatime/javatime_offsetdatetime_of.htm)从年、月、日、小时、分钟、秒、纳秒和偏移量获取 `OffsetDateTime` 的实例。 |
| 41 | [`of(LocalDate 日期、LocalTime 时间、ZoneOffset 偏移量)`](/javatime/javatime_offsetdatetime_of1.htm)从日期、时间和偏移量获取 `OffsetDateTime` 的实例。 |
| 42 | [`of(LocalDateTime dateTime, ZoneOffset 偏移量)`](/javatime/javatime_offsetdatetime_of2.htm)从日期时间和偏移量获取 `OffsetDateTime` 的实例。 |
| 43 | [`ofInstant（即时即时，ZoneId 区域）`](/javatime/javatime_offsetdatetime_ofinstant.htm)从 `Instant` 和区域 ID 获取 `OffsetDateTime` 的实例。 |
| 44 | [`parse（CharSequence 文本）`](/javatime/javatime_offsetdatetime_parse.htm)从文本字符串（例如 2007-12-03T10:15:30）获取 `OffsetDateTime` 的实例。 |
| 45 | [`parse（CharSequence文本，DateTimeFormatter格式化程序）`](/javatime/javatime_offsetdatetime_parse1.htm)使用特定格式化程序从文本字符串获取 `OffsetDateTime` 的实例。 |
| 46 | [`plus(long amountToAdd, TemporalUnit 单位)`](/javatime/javatime_offsetdatetime_plus.htm)返回此日期时间的副本，并添加指定的金额。 |
| 47 | [`plus(TemporalAmount amountToAdd)`](/javatime/javatime_offsetdatetime_plus1.htm)返回此日期时间的副本，并添加指定的金额。 |
| 48 | [`plusDays(long daysToAdd)`](/javatime/javatime_offsetdatetime_plusdays.htm)返回此 `OffsetDateTime` 的副本，并添加指定的天数。 |
| 49 | [`plusHours(长小时ToAdd)`](/javatime/javatime_offsetdatetime_plushours.htm)返回此 `OffsetDateTime` 的副本，并添加指定的小时数。 |
| 50 | [`plusMinutes(长分钟ToAdd)`](/javatime/javatime_offsetdatetime_plusminutes.htm)返回此 `OffsetDateTime` 的副本，并添加指定的分钟数。 |
| 51 | [`plusMonths(长月数ToAdd)`](/javatime/javatime_offsetdatetime_plusmonths.htm)返回此 `OffsetDateTime` 的副本，并添加指定的月数。 |
| 52 | [`plusNanos（长纳秒）`](/javatime/javatime_offsetdatetime_plusnanos.htm)返回此 `OffsetDateTime` 的副本，并添加指定的纳秒数。 |
| 53 | [`plusSeconds(长秒)`](/javatime/javatime_offsetdatetime_plusseconds.htm)返回此 `OffsetDateTime` 的副本，并添加指定的秒数。 |
| 54 | [`plusWeeks(long weekToAdd)`](/javatime/javatime_offsetdatetime_plusweeks.htm)返回此 `OffsetDateTime` 的副本，并添加指定的周数。 |
| 55 | [`plusYears(longyearsToAdd)`](/javatime/javatime_offsetdatetime_plusyears.htm)返回此 `OffsetDateTime` 的副本，并添加指定的年数。 |
| 56 | [`query(TemporalQuery<R> 查询)`](/javatime/javatime_offsetdatetime_query.htm)使用指定的查询查询此日期时间。 |
| 57 | [`range（TemporalField字段）`](/javatime/javatime_offsetdatetime_range.htm)获取指定字段的有效值范围。 |
| 58 | [`timeLineOrder()`](/javatime/javatime_offsetdatetime_timelineorder.htm)获取一个比较器，该比较器仅根据时刻比较两个 `OffsetDateTime` 实例。 |
| 59 | [`toEpochSecond()`](/javatime/javatime_offsetdatetime_toepochsecond.htm)将此日期时间转换为从 1970-01-01T00:00:00Z 纪元开始的秒数。 |
| 60 | [`toInstant()`](/javatime/javatime_offsetdatetime_toinstant.htm)将此日期时间转换为即时。 |
| 61 | [`toLocalDate()`](/javatime/javatime_offsetdatetime_tolocaldate.htm)获取此日期时间的 `LocalDate` 部分。 |
| 62 | [`toLocalDateTime()`](/javatime/javatime_offsetdatetime_tolocaldatetime.htm)获取此日期时间的 `LocalDateTime` 部分。 |
| 63 | [`toLocalTime()`](/javatime/javatime_offsetdatetime_tolocaltime.htm)获取此日期时间的 `LocalTime` 部分。 |
| 64 | [`toOffsetTime()`](/javatime/javatime_offsetdatetime_tooffsettime.htm)获取此日期时间的 `OffsetTime` 部分。 |
| 65 | [`toString()`](/javatime/javatime_offsetdatetime_tostring.htm)将此日期输出为字符串，例如 2007-12-03T10:15:30。 |
| 66 | [`toZonedDateTime()`](/javatime/javatime_offsetdatetime_tozoneddatetime.htm)使用偏移量作为区域 ID 将此日期时间转换为 `ZonedDateTime`。 |
| 67 | [`truncatedTo（TemporalUnit 单位）`](/javatime/javatime_offsetdatetime_truncatedto.htm)返回此 `OffsetDateTime` 的副本，其中时间被截断。 |
| 68 | [`until（Temporal endExclusive，TemporalUnit 单位）`](/javatime/javatime_offsetdatetime_until.htm)按照指定单位计算距另一个日期时间的时间量。 |
| 69 | [`with(TemporalAdjuster 调整器)`](/javatime/javatime_offsetdatetime_with.htm)返回此日期时间的调整后的副本。 |
| 70 | [`with（TemporalField 字段，long newValue）`](/javatime/javatime_offsetdatetime_with1.htm)返回此日期时间的副本，并将指定字段设置为新值。 |
| 71 | [`withDayOfMonth(int dayOfMonth)`](/javatime/javatime_offsetdatetime_withdayofmonth.htm)返回此 `OffsetDateTime` 的副本，其中日期已更改。 |
| 72 | [`withDayOfYear(int dayOfYear)`](/javatime/javatime_offsetdatetime_withdayofyear.htm)返回此 `OffsetDateTime` 的副本，其中年份已更改。 |
| 73 | [`withHour(int hour)`](/javatime/javatime_offsetdatetime_withhour.htm)返回此 `OffsetDateTime` 的副本，其中更改了一天中的小时。 |
| 74 | [`withMinute(int 分钟)`](/javatime/javatime_offsetdatetime_withminute.htm)返回此 `OffsetDateTime` 的副本，并更改​​小时的分钟数。 |
| 75 | [`withMonth(int 月份)`](/javatime/javatime_offsetdatetime_withmonth.htm)返回此 `OffsetDateTime` 的副本，其中年份月份已更改。 |
| 76 | [`withNano(int nanoOfSecond)`](/javatime/javatime_offsetdatetime_withnano.htm)返回此 `OffsetDateTime` 的副本，并更改​​纳秒数。 |
| 77 | [`withOffsetSameInstant(ZoneOffset 偏移量)`](/javatime/javatime_offsetdatetime_withoffsetsameinstant.htm)返回此 `OffsetDateTime` 的副本，具有指定的偏移量，确保结果是在同一时刻。 |
| 78 | [`withOffsetSameLocal(ZoneOffset 偏移量)`](/javatime/javatime_offsetdatetime_withoffsetsamelocal.htm)返回此 `OffsetDateTime` 的副本，具有指定的偏移量，确保结果具有相同的本地日期时间。 |
| 79 | [`withSecond(int 秒)`](/javatime/javatime_offsetdatetime_withsecond.htm)返回此 `OffsetDateTime` 的副本，并更改​​分钟秒数。 |
| 80 | [`withYear(intyear)`](/javatime/javatime_offsetdatetime_withyear.htm)返回此 `OffsetDateTime` 的副本，其中年份已更改。 |

## 继承的方法
*   `Java.lang.Object`