# java.time.OffsetDateTime 类

* * *

## 介绍

java.time.OffsetDateTime类表示与 ISO-8601 日历系统中的 UTC/格林威治有偏移的日期时间，例如 2007-12-03T10:15:30+01:00 **。**

## 类声明

**以下是java.time.OffsetDateTime**类的声明-

```
public final class OffsetDateTime
   extends Object
      implements Temporal, TemporalAdjuster, Comparable<OffsetDateTime>, Serializable

```

## 场地

**以下是java.time.OffsetDateTime**类的字段-

*   **static OffsetDateTime MAX** - 支持的最大 OffsetDateTime，'+999999999-12-31T23:59:59.999999999+18:00'。

*   **static OffsetDateTime MIN** - 支持的最小 OffsetDateTime，'-999999999-01-01T00:00:00-18:00'。

## 类方法

| 先生。 | 方法及说明 |
| 1 | [Temporal adjustmentInto(Temporal 时间)](/javatime/javatime_offsetdatetime_adjustinto.htm)调整指定的时间对象，使其具有与该对象相同的日期和时间。 |
| 2 | [ZonedDateTime atZoneSameInstant(ZoneId 区域)](/javatime/javatime_offsetdatetime_atzonesameinstant.htm)将此日期时间与时区组合以创建 ZonedDateTime，确保结果具有相同的时刻。 |
| 3 | [ZonedDateTime atZoneSimilarLocal(ZoneId zone)](/javatime/javatime_offsetdatetime_atzonesimilarlocal.htm)将此日期时间与时区结合起来创建一个 ZonedDateTime ，尝试保持相同的本地日期和时间。 |
| 4 | [int CompareTo(OffsetDateTime 其他)](/javatime/javatime_offsetdatetime_compareto.htm)将此日期时间与另一个日期时间进行比较。 |
| 5 | [布尔等于（对象 obj）](/javatime/javatime_offsetdatetime_equals.htm)检查此日期时间是否等于另一个日期时间。 |
| 6 | [字符串格式（DateTimeFormatter格式化程序）](/javatime/javatime_offsetdatetime_format.htm)使用指定的格式化程序格式化该日期时间。 |
| 7 | [来自（TemporalAccessor 时间）的静态 OffsetDateTime](/javatime/javatime_offsetdatetime_from.htm)从时间对象获取 OffsetDateTime 的实例。 |
| 8 | [int get(TemporalField 字段)](/javatime/javatime_offsetdatetime_get.htm)获取此日期时间中指定字段的 int 值。 |
| 9 | [int getDayOfMonth()](/javatime/javatime_offsetdatetime_getdayofmonth.htm)获取月份中的日期字段。 |
| 10 | [DayOfWeek getDayOfWeek()](/javatime/javatime_offsetdatetime_getdayofweek.htm)获取星期几字段，它是枚举 DayOfWeek。 |
| 11 | [int getDayOfYear()](/javatime/javatime_offsetdatetime_getdayofyear.htm)获取年份字段。 |
| 12 | [int getHour()](/javatime/javatime_offsetdatetime_gethour.htm)获取一天中的小时字段。 |
| 13 | [long getLong(TemporalField 字段)](/javatime/javatime_offsetdatetime_getlong.htm)获取此日期时间中指定字段的长整型值。 |
| 14 | [月份 getMinute()](/javatime/javatime_offsetdatetime_getminute.htm)获取分钟字段。 |
| 15 | [月份 getMonth()](/javatime/javatime_offsetdatetime_getmonth.htm)使用 Month 枚举获取年份字段。 |
| 16 | [int getMonthValue()](/javatime/javatime_offsetdatetime_getmonthvalue.htm)获取从 1 到 12 的月份字段。 |
| 17 号 | [int getNano()](/javatime/javatime_offsetdatetime_getnano.htm)获取纳秒级字段。 |
| 18 | [ZoneOffset getOffset()](/javatime/javatime_offsetdatetime_getoffset.htm)获取区域偏移量，例如“+01:00”。 |
| 19 | [int getSecond()](/javatime/javatime_offsetdatetime_getsecond.htm)获取第二分钟字段。 |
| 20 | [int getYear()](/javatime/javatime_offsetdatetime_getyear.htm)获取年份字段。 |
| 21 | [int 哈希码()](/javatime/javatime_offsetdatetime_hashcode.htm)该日期时间的哈希码。 |
| 22 | [boolean isAfter(OffsetDateTime other)](/javatime/javatime_offsetdatetime_isafter.htm)检查此日期时间是否晚于指定的日期时间。 |
| 23 | [boolean isBefore(OffsetDateTime other)](/javatime/javatime_offsetdatetime_isbefore.htm)检查此日期时间是否早于指定的日期时间。 |
| 24 | [布尔 isEqual(OffsetDateTime other)](/javatime/javatime_offsetdatetime_isequal.htm)检查此日期时间是否等于指定的日期时间。 |
| 25 | [boolean isSupported(TemporalField 字段)](/javatime/javatime_offsetdatetime_issupported.htm)检查指定字段是否受支持。 |
| 26 | [boolean isSupported(TemporalUnit 单位)](/javatime/javatime_offsetdatetime_issupported1.htm)检查指定的单位是否受支持。 |
| 27 | [OffsetDateTime minus(long amountToSubtract, TemporalUnit 单位)](/javatime/javatime_offsetdatetime_minus.htm)返回此日期时间的副本并减去指定的金额。 |
| 28 | [OffsetDateTime minus(TemporalAmount amountToSubtract)](/javatime/javatime_offsetdatetime_minus1.htm)返回此日期时间的副本并减去指定的金额。 |
| 29 | **OffsetDateTime minusDays(long daysToSubtract)**返回此 OffsetDateTime 的副本，并减去指定的天数。 |
| 30 | [OffsetDateTime minusHours(long hoursToSubtract)](/javatime/javatime_offsetdatetime_minushours.htm)返回此 OffsetDateTime 的副本，并减去指定的小时数。 |
| 31 | [OffsetDateTime minusMinutes(长分钟ToSubtract)](/javatime/javatime_offsetdatetime_minusminutes.htm)返回此 OffsetDateTime 的副本，并减去指定的分钟数。 |
| 32 | [OffsetDateTime minusMonths(长月数减去)](/javatime/javatime_offsetdatetime_minusmonths.htm)返回此 OffsetDateTime 的副本，并减去指定的月数。 |
| 33 | [OffsetDateTime minusNanos(长纳秒)](/javatime/javatime_offsetdatetime_minusnanos.htm)返回此 OffsetDateTime 的副本，并减去指定的纳秒数。 |
| 34 | [OffsetDateTime minusSeconds(长秒)](/javatime/javatime_offsetdatetime_minusseconds.htm)返回此 OffsetDateTime 的副本，并减去指定的秒数。 |
| 35 | [OffsetDateTime minusWeeks(long weekToSubtract)](/javatime/javatime_offsetdatetime_minusweeks.htm)返回此 OffsetDateTime 的副本，并减去指定的周数。 |
| 36 | [OffsetDateTime minusYears(longyearsToSubtract)](/javatime/javatime_offsetdatetime_minusyears.htm)返回此 OffsetDateTime 的副本，并减去指定的年数。 |
| 37 | [静态 OffsetDateTime now()](/javatime/javatime_offsetdatetime_now.htm)从默认时区的系统时钟获取当前日期时间。 |
| 38 | [现在静态 OffsetDateTime（时钟）](/javatime/javatime_offsetdatetime_now1.htm)从指定时钟获取当前日期时间。 |
| 39 | [现在静态 OffsetDateTime（ZoneId 区域）](/javatime/javatime_offsetdatetime_now2.htm)从指定时区的系统时钟获取当前日期时间。 |
| 40 | [静态 OffsetDateTime of(int 年、int 月、int dayOfMonth、int 小时、int 分钟、int 秒、int nanoOfSecond、ZoneOffset 偏移量)](/javatime/javatime_offsetdatetime_of.htm)从年、月、日、小时、分钟、秒、纳秒和偏移量获取 OffsetDateTime 的实例。 |
| 41 | [static OffsetDateTime of(LocalDate 日期、LocalTime 时间、ZoneOffset 偏移量)](/javatime/javatime_offsetdatetime_of1.htm)从日期、时间和偏移量获取 OffsetDateTime 的实例。 |
| 42 | [静态 OffsetDateTime of(LocalDateTime dateTime, ZoneOffset 偏移量)](/javatime/javatime_offsetdatetime_of2.htm)从日期时间和偏移量获取 OffsetDateTime 的实例。 |
| 43 | [static OffsetDateTime ofInstant（即时即时，ZoneId 区域）](/javatime/javatime_offsetdatetime_ofinstant.htm)从 Instant 和区域 ID 获取 OffsetDateTime 的实例。 |
| 44 | [静态 OffsetDateTime 解析（CharSequence 文本）](/javatime/javatime_offsetdatetime_parse.htm)从文本字符串（例如 2007-12-03T10:15:30）获取 OffsetDateTime 的实例。 |
| 45 | [静态OffsetDateTime解析（CharSequence文本，DateTimeFormatter格式化程序）](/javatime/javatime_offsetdatetime_parse1.htm)使用特定格式化程序从文本字符串获取 OffsetDateTime 的实例。 |
| 46 | [OffsetDateTime plus(long amountToAdd, TemporalUnit 单位)](/javatime/javatime_offsetdatetime_plus.htm)返回此日期时间的副本，并添加指定的金额。 |
| 47 | [OffsetDateTime plus(TemporalAmount amountToAdd)](/javatime/javatime_offsetdatetime_plus1.htm)返回此日期时间的副本，并添加指定的金额。 |
| 48 | [OffsetDateTime plusDays(long daysToAdd)](/javatime/javatime_offsetdatetime_plusdays.htm)返回此 OffsetDateTime 的副本，并添加指定的天数。 |
| 49 | [OffsetDateTime plusHours(长小时ToAdd)](/javatime/javatime_offsetdatetime_plushours.htm)返回此 OffsetDateTime 的副本，并添加指定的小时数。 |
| 50 | [OffsetDateTime plusMinutes(长分钟ToAdd)](/javatime/javatime_offsetdatetime_plusminutes.htm)返回此 OffsetDateTime 的副本，并添加指定的分钟数。 |
| 51 | [OffsetDateTime plusMonths(长月数ToAdd)](/javatime/javatime_offsetdatetime_plusmonths.htm)返回此 OffsetDateTime 的副本，并添加指定的月数。 |
| 52 | [OffsetDateTime plusNanos（长纳秒）](/javatime/javatime_offsetdatetime_plusnanos.htm)返回此 OffsetDateTime 的副本，并添加指定的纳秒数。 |
| 53 | [OffsetDateTime plusSeconds(长秒)](/javatime/javatime_offsetdatetime_plusseconds.htm)返回此 OffsetDateTime 的副本，并添加指定的秒数。 |
| 54 | [OffsetDateTime plusWeeks(long weekToAdd)](/javatime/javatime_offsetdatetime_plusweeks.htm)返回此 OffsetDateTime 的副本，并添加指定的周数。 |
| 55 | [OffsetDateTime plusYears(longyearsToAdd)](/javatime/javatime_offsetdatetime_plusyears.htm)返回此 OffsetDateTime 的副本，并添加指定的年数。 |
| 56 | [<R> R 查询(TemporalQuery<R> 查询)](/javatime/javatime_offsetdatetime_query.htm)使用指定的查询查询此日期时间。 |
| 57 | [ValueRange范围（TemporalField字段）](/javatime/javatime_offsetdatetime_range.htm)获取指定字段的有效值范围。 |
| 58 | [静态比较器<OffsetDateTime> timeLineOrder()](/javatime/javatime_offsetdatetime_timelineorder.htm)获取一个比较器，该比较器仅根据时刻比较两个 OffsetDateTime 实例。 |
| 59 | [长toEpochSecond()](/javatime/javatime_offsetdatetime_toepochsecond.htm)将此日期时间转换为从 1970-01-01T00:00:00Z 纪元开始的秒数。 |
| 60 | [即时到即时()](/javatime/javatime_offsetdatetime_toinstant.htm)将此日期时间转换为即时。 |
| 61 | [本地日期到本地日期()](/javatime/javatime_offsetdatetime_tolocaldate.htm)获取此日期时间的 LocalDate 部分。 |
| 62 | [本地日期时间 to 本地日期时间()](/javatime/javatime_offsetdatetime_tolocaldatetime.htm)获取此日期时间的 LocalDateTime 部分。 |
| 63 | [本地时间 to 本地时间()](/javatime/javatime_offsetdatetime_tolocaltime.htm)获取此日期时间的 LocalTime 部分。 |
| 64 | [偏移时间 toOffsetTime()](/javatime/javatime_offsetdatetime_tooffsettime.htm)获取此日期时间的 OffsetTime 部分。 |
| 65 | [字符串转字符串()](/javatime/javatime_offsetdatetime_tostring.htm)将此日期输出为字符串，例如 2007-12-03T10:15:30。 |
| 66 | [ZonedDateTime toZonedDateTime()](/javatime/javatime_offsetdatetime_tozoneddatetime.htm)使用偏移量作为区域 ID 将此日期时间转换为 ZonedDateTime。 |
| 67 | [OffsetDateTime truncatedTo（TemporalUnit 单位）](/javatime/javatime_offsetdatetime_truncatedto.htm)返回此 OffsetDateTime 的副本，其中时间被截断。 |
| 68 | [长直到（Temporal endExclusive，TemporalUnit 单位）](/javatime/javatime_offsetdatetime_until.htm)按照指定单位计算距另一个日期时间的时间量。 |
| 69 | [OffsetDateTime with(TemporalAdjuster 调整器)](/javatime/javatime_offsetdatetime_with.htm)返回此日期时间的调整后的副本。 |
| 70 | [OffsetDateTime with（TemporalField 字段，long newValue）](/javatime/javatime_offsetdatetime_with1.htm)返回此日期时间的副本，并将指定字段设置为新值。 |
| 71 | [OffsetDateTime withDayOfMonth(int dayOfMonth)](/javatime/javatime_offsetdatetime_withdayofmonth.htm)返回此 OffsetDateTime 的副本，其中日期已更改。 |
| 72 | [OffsetDateTime withDayOfYear(int dayOfYear)](/javatime/javatime_offsetdatetime_withdayofyear.htm)返回此 OffsetDateTime 的副本，其中年份已更改。 |
| 73 | [OffsetDateTime withHour(int hour)](/javatime/javatime_offsetdatetime_withhour.htm)返回此 OffsetDateTime 的副本，其中更改了一天中的小时。 |
| 74 | [OffsetDateTime withMinute(int 分钟)](/javatime/javatime_offsetdatetime_withminute.htm)返回此 OffsetDateTime 的副本，并更改​​小时的分钟数。 |
| 75 | [OffsetDateTime withMonth(int 月份)](/javatime/javatime_offsetdatetime_withmonth.htm)返回此 OffsetDateTime 的副本，其中年份月份已更改。 |
| 76 | [OffsetDateTime withNano(int nanoOfSecond)](/javatime/javatime_offsetdatetime_withnano.htm)返回此 OffsetDateTime 的副本，并更改​​纳秒数。 |
| 77 | [OffsetDateTime withOffsetSameInstant(ZoneOffset 偏移量)](/javatime/javatime_offsetdatetime_withoffsetsameinstant.htm)返回此 OffsetDateTime 的副本，具有指定的偏移量，确保结果是在同一时刻。 |
| 78 | [OffsetDateTime withOffsetSameLocal(ZoneOffset 偏移量)](/javatime/javatime_offsetdatetime_withoffsetsamelocal.htm)返回此 OffsetDateTime 的副本，具有指定的偏移量，确保结果具有相同的本地日期时间。 |
| 79 | [OffsetDateTime withSecond(int 秒)](/javatime/javatime_offsetdatetime_withsecond.htm)返回此 OffsetDateTime 的副本，并更改​​分钟秒数。 |
| 80 | [OffsetDateTime withYear(intyear)](/javatime/javatime_offsetdatetime_withyear.htm)返回此 OffsetDateTime 的副本，其中年份已更改。 |

## 继承的方法

该类继承了以下类的方法 -

*   Java.lang.Object