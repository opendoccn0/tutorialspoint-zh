# java.time.LocalDateTime 类

* * *

## 介绍

java.time.LocalDateTime类表示 ISO-8601 日历系统中不带时区**的**日期时间，例如 2007-12-03T10:15:30。

## 类声明

**以下是java.time.LocalDateTime**类的声明-

```
public final class LocalDateTime
   extends Object
      implements Temporal, TemporalAdjuster, ChronoLocalDateTime, Serializable 
```

## 场地

**以下是java.time.LocalDateTime**类的字段-

*   **static LocalDateTime MAX** - 支持的最大 LocalDateTime，'+999999999-12-31T23:59:59.999999999'。

*   **static LocalDateTime MIN** - 支持的最小 LocalDateTime，'-999999999-01-01T00:00:00'。

## 类方法

| 先生。 | 方法及说明 |
| 1 | [Temporal adjustmentInto(Temporal 时间)](/javatime/javatime_localdatetime_adjustInto.htm)调整指定的时间对象，使其具有与该对象相同的日期和时间。 |
| 2 | [OffsetDateTime atOffset(ZoneOffset 偏移量)](/javatime/javatime_localdatetime_atoffset.htm)将此日期时间与偏移时间相结合以创建 OffsetDateTime。 |
| 3 | [ZonedDateTime atZone(ZoneId zone)](/javatime/javatime_localdatetime_atzone.htm)将此日期时间与时区组合以创建 ZonedDateTime。 |
| 4 | [int CompareTo(ChronoLocalDateTime<?> 其他)](/javatime/javatime_localdatetime_compareto.htm)将此日期时间与另一个日期时间进行比较。 |
| 5 | [布尔等于（对象 obj）](/javatime/javatime_localdatetime_equals.htm)检查此日期时间是否等于另一个日期时间。 |
| 6 | [字符串格式（DateTimeFormatter格式化程序）](/javatime/javatime_localdatetime_format.htm)使用指定的格式化程序格式化该日期时间。 |
| 7 | [来自（TemporalAccessor 时间）的静态 LocalDateTime](/javatime/javatime_localdatetime_from.htm)从时间对象获取 LocalDateTime 的实例。 |
| 8 | [int get(TemporalField 字段)](/javatime/javatime_localdatetime_get.htm)获取此日期时间中指定字段的 int 值。 |
| 9 | [int getDayOfMonth()](/javatime/javatime_localdatetime_getdayofmonth.htm)获取月份中的日期字段。 |
| 10 | [DayOfWeek getDayOfWeek()](/javatime/javatime_localdatetime_getdayofweek.htm)获取星期几字段，它是枚举 DayOfWeek。 |
| 11 | [int getDayOfYear()](/javatime/javatime_localdatetime_getdayofyear.htm)获取年份字段。 |
| 12 | [int getHour()](/javatime/javatime_localdatetime_gethour.htm)获取一天中的小时字段。 |
| 13 | [long getLong(TemporalField 字段)](/javatime/javatime_localdatetime_getlong.htm)获取此日期时间中指定字段的长整型值。 |
| 14 | [月份 getMinute()](/javatime/javatime_localdatetime_getminute.htm)获取分钟字段。 |
| 15 | [月份 getMonth()](/javatime/javatime_localdatetime_getmonth.htm)使用 Month 枚举获取年份字段。 |
| 16 | [int getMonthValue()](/javatime/javatime_localdatetime_getmonthvalue.htm)获取从 1 到 12 的月份字段。 |
| 17 号 | [int getNano()](/javatime/javatime_localdatetime_getnano.htm)获取纳秒级字段。 |
| 18 | [int getSecond()](/javatime/javatime_localdatetime_getsecond.htm)获取第二分钟字段。 |
| 19 | [int getYear()](/javatime/javatime_localdatetime_getyear.htm)获取年份字段。 |
| 20 | [int 哈希码()](/javatime/javatime_localdatetime_hashcode.htm)该日期时间的哈希码。 |
| 21 | [boolean isAfter(ChronoLocalDateTime<?> 其他)](/javatime/javatime_localdatetime_isafter.htm)检查此日期时间是否晚于指定的日期时间。 |
| 22 | [boolean isBefore(ChronoLocalDateTime<?> 其他)](/javatime/javatime_localdatetime_isbefore.htm)检查此日期时间是否早于指定的日期时间。 |
| 23 | [boolean isEqual(ChronoLocalDateTime<?> 其他)](/javatime/javatime_localdatetime_isequal.htm)检查此日期时间是否等于指定的日期时间。 |
| 24 | [boolean isSupported(TemporalField 字段)](/javatime/javatime_localdatetime_issupported.htm)检查指定字段是否受支持。 |
| 25 | [boolean isSupported(TemporalUnit 单位)](/javatime/javatime_localdatetime_issupported1.htm)检查指定的单位是否受支持。 |
| 26 | [LocalDateTime minus(long amountToSubtract, TemporalUnit 单位)](/javatime/javatime_localdatetime_minus.htm)返回此日期时间的副本并减去指定的金额。 |
| 27 | [LocalDateTime minus(TemporalAmount amountToSubtract)](/javatime/javatime_localdatetime_minus1.htm)返回此日期时间的副本并减去指定的金额。 |
| 28 | [LocalDateTime minusDays(long daysToSubtract)](/javatime/javatime_localdatetime_minusdays.htm)返回此 LocalDateTime 的副本，并减去指定的天数。 |
| 29 | [LocalDateTime minusHours(长小时ToSubtract)](/javatime/javatime_localdatetime_minushours.htm)返回此 LocalDateTime 的副本，并减去指定的小时数。 |
| 30 | [LocalDateTime minusMinutes(长分钟ToSubtract)](/javatime/javatime_localdatetime_minusminutes.htm)返回此 LocalDateTime 的副本，并减去指定的分钟数。 |
| 31 | [LocalDateTime minusMonths(长月数ToSubtract)](/javatime/javatime_localdatetime_minusmonths.htm)返回此 LocalDateTime 的副本，并减去指定的月数。 |
| 32 | [LocalDateTime minusNanos(长纳秒)](/javatime/javatime_localdatetime_minusnanos.htm)返回此 LocalDateTime 的副本，并减去指定的纳秒数。 |
| 33 | [LocalDateTime minusSeconds(长秒)](/javatime/javatime_localdatetime_minusseconds.htm)返回此 LocalDateTime 的副本，并减去指定的秒数。 |
| 34 | [LocalDateTime minusWeeks(long weekToSubtract)](/javatime/javatime_localdatetime_minusweeks.htm)返回此 LocalDateTime 的副本，并减去指定的周数。 |
| 35 | [LocalDateTime minusYears(longyearsToSubtract)](/javatime/javatime_localdatetime_minusyears.htm)返回此 LocalDateTime 的副本，并减去指定的年数。 |
| 36 | [静态 LocalDateTime now()](/javatime/javatime_localdatetime_now.htm)从默认时区的系统时钟获取当前日期时间。 |
| 37 | [现在静态 LocalDateTime（时钟）](/javatime/javatime_localdatetime_now1.htm)从指定时钟获取当前日期时间。 |
| 38 | [现在静态 LocalDateTime（ZoneId 区域）](/javatime/javatime_localdatetime_now2.htm)从指定时区的系统时钟获取当前日期时间。 |
| 39 | [静态 LocalDateTime of(int 年、int 月、int dayOfMonth、int 小时、int 分钟)](/javatime/javatime_localdatetime_of.htm)从年、月、日、小时和分钟获取 LocalDateTime 的实例，将秒和纳秒设置为零。 |
| 40 | [静态 LocalDateTime of(int 年、int 月、int dayOfMonth、int 小时、int 分钟、int 秒)](/javatime/javatime_localdatetime_of1.htm)从年、月、日、小时、分钟和秒获取 LocalDateTime 的实例，并将纳秒设置为零。 |
| 41 | [静态 LocalDateTime of(int 年、int 月、int dayOfMonth、int 小时、int 分钟、int 秒、int nanoOfSecond)](/javatime/javatime_localdatetime_of2.htm)从年、月、日、小时、分钟、秒和纳秒获取 LocalDateTime 的实例。 |
| 42 | [静态 LocalDateTime of(int 年、Month 月、int dayOfMonth、int 小时、int 分钟、int 秒)](/javatime/javatime_localdatetime_of3.htm)从年、月、日、小时、分钟和秒获取 LocalDateTime 的实例，并将纳秒设置为零。 |
| 43 | [静态 LocalDateTime of(int 年、Month 月、int dayOfMonth、int 小时、int 分钟、int 秒、int nanoOfSecond)](/javatime/javatime_localdatetime_of4.htm)从年、月、日、小时、分钟、秒和纳秒获取 LocalDateTime 的实例。 |
| 44 | [静态 LocalDateTime of（LocalDate 日期，LocalTime 时间）](/javatime/javatime_localdatetime_of5.htm)从日期和时间获取 LocalDateTime 的实例。 |
| 45 | [static LocalDateTime ofEpochSecond(long epochSecond, int nanoOfSecond, ZoneOffset 偏移量)](/javatime/javatime_localdatetime_ofepochsecond.htm)获取 1970-01-01T00:00:00Z 纪元的 LocalDateTime 实例。 |
| 46 | [static LocalDateTime ofInstant（即时即时，ZoneId 区域）](/javatime/javatime_localdatetime_ofinstant.htm)从 Instant 和区域 ID 获取 LocalDateTime 的实例。 |
| 47 | [静态 LocalDateTime 解析（CharSequence 文本）](/javatime/javatime_localdatetime_parse.htm)从文本字符串（例如 2007-12-03T10:15:30）获取 LocalDateTime 的实例。 |
| 48 | [静态 LocalDateTime 解析（CharSequence 文本，DateTimeFormatter 格式化程序）](/javatime/javatime_localdatetime_parse1.htm)使用特定格式化程序从文本字符串获取 LocalDateTime 的实例。 |
| 49 | [LocalDateTime plus(long amountToAdd, TemporalUnit 单位)](/javatime/javatime_localdatetime_plus.htm)返回此日期时间的副本，并添加指定的金额。 |
| 50 | [LocalDateTime plus(TemporalAmount amountToAdd)](/javatime/javatime_localdatetime_plus1.htm)返回此日期时间的副本，并添加指定的金额。 |
| 51 | [LocalDateTime plusDays(long daysToAdd)](/javatime/javatime_localdatetime_plusdays.htm)返回此 LocalDateTime 的副本，并添加指定的天数。 |
| 52 | [LocalDateTime plusHours(长小时ToAdd)](/javatime/javatime_localdatetime_plushours.htm)返回此 LocalDateTime 的副本，并添加指定的小时数。 |
| 53 | [LocalDateTime plusMinutes(长分钟ToAdd)](/javatime/javatime_localdatetime_plusminutes.htm)返回此 LocalDateTime 的副本，并添加指定的分钟数。 |
| 54 | [LocalDateTime plusMonths(长月数ToAdd)](/javatime/javatime_localdatetime_plusmonths.htm)返回此 LocalDateTime 的副本，并添加指定的月数。 |
| 55 | [LocalDateTime plusNanos（长纳秒）](/javatime/javatime_localdatetime_plusnanos.htm)返回此 LocalDateTime 的副本，并添加指定的纳秒数。 |
| 56 | [LocalDateTime plusSeconds(长秒)](/javatime/javatime_localdatetime_plusseconds.htm)返回此 LocalDateTime 的副本，并添加指定的秒数。 |
| 57 | [LocalDateTime plusWeeks(long weekToAdd)](/javatime/javatime_localdatetime_plusweeks.htm)返回此 LocalDateTime 的副本，并添加指定的周数。 |
| 58 | [LocalDateTime plusYears(longyearsToAdd)](/javatime/javatime_localdatetime_plusyears.htm)返回此 LocalDateTime 的副本，并添加指定的年数。 |
| 59 | [<R> R 查询(TemporalQuery<R> 查询)](/javatime/javatime_localdatetime_query.htm)使用指定的查询查询此日期时间。 |
| 60 | [ValueRange范围（TemporalField字段）](/javatime/javatime_localdatetime_range.htm)获取指定字段的有效值范围。 |
| 61 | [本地日期到本地日期()](/javatime/javatime_localdatetime_tolocaldate.htm)获取此日期时间的 LocalDate 部分。 |
| 62 | [本地时间 to 本地时间()](/javatime/javatime_localdatetime_tolocaltime.htm)获取此日期时间的 LocalTime 部分。 |
| 63 | [字符串转字符串()](/javatime/javatime_localdatetime_tostring.htm)将此日期输出为字符串，例如 2007-12-03T10:15:30。 |
| 64 | [LocalDateTime truncatedTo（TemporalUnit 单位）](/javatime/javatime_localdatetime_truncatedto.htm)返回此 LocalDateTime 的副本，其中时间被截断。 |
| 65 | [长直到（Temporal endExclusive，TemporalUnit 单位）](/javatime/javatime_localdatetime_until.htm)按照指定单位计算距另一个日期时间的时间量。 |
| 66 | [LocalDateTime with(TemporalAdjuster 调节器)](/javatime/javatime_localdatetime_with.htm)返回此日期时间的调整后的副本。 |
| 67 | [LocalDateTime with（TemporalField 字段，long newValue）](/javatime/javatime_localdatetime_with1.htm)返回此日期时间的副本，并将指定字段设置为新值。 |
| 68 | [LocalDateTime withDayOfMonth(int dayOfMonth)](/javatime/javatime_localdatetime_withdayofmonth.htm)返回此 LocalDateTime 的副本，其中日期已更改。 |
| 69 | [LocalDateTime withDayOfYear(int dayOfYear)](/javatime/javatime_localdatetime_withdayofyear.htm)返回此 LocalDateTime 的副本，其中年份已更改。 |
| 70 | [LocalDateTime withHour(int hour)](/javatime/javatime_localdatetime_withhour.htm)返回此 LocalDateTime 的副本，其中更改了一天中的小时。 |
| 71 | [LocalDateTime withMinute(int 分钟)](/javatime/javatime_localdatetime_withminute.htm)返回此 LocalDateTime 的副本，其中分钟已更改。 |
| 72 | [LocalDateTime withMonth(int 月份)](/javatime/javatime_localdatetime_withmonth.htm)返回此 LocalDateTime 的副本，其中年份月份已更改。 |
| 73 | [LocalDateTime withNano(int nanoOfSecond)](/javatime/javatime_localdatetime_withnano.htm)返回此 LocalDateTime 的副本，并更改​​纳秒级。 |
| 74 | [LocalDateTime withSecond(int 秒)](/javatime/javatime_localdatetime_withsecond.htm)返回此 LocalDateTime 的副本，并更改​​分钟秒数。 |
| 75 | [LocalDateTime withYear(intyear)](/javatime/javatime_localdatetime_withyear.htm)返回此 LocalDateTime 的副本，其中年份已更改。 |

## 继承的方法

该类继承了以下类的方法 -

*   Java.lang.Object