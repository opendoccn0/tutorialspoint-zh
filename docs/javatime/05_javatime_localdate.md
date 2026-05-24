# java.time.LocalDate 类

* * *

## 介绍

java.time.LocalDate类表示 ISO-8601 日历系统中没有时区**的**日期，例如 2007-12-03。

## 类声明

**以下是java.time.LocalDate**类的声明-

```
public final class LocalDate
   extends Object
      implements Temporal, TemporalAdjuster, ChronoLocalDate, Serializable

```

## 场地

*   **以下是java.time.LocalDate**类的字段-

*   **static LocalDate MAX** - 支持的最大 LocalDate，'+999999999-12-31'。

*   **static LocalDate MIN** - 支持的最小 LocalDate，'-999999999-01-01'。

## 类方法

| 先生。 | 方法及说明 |
| 1 | [Temporal adjustmentInto(Temporal 时间)](/javatime/javatime_localdate_adjustInto.htm)调整指定的时间对象以使其具有与该对象相同的日期。 |
| 2 | [LocalDateTime atStartOfDay()](/javatime/javatime_localdate_atstartofday.htm)将此日期与午夜时间相结合以创建此日期开始处的 LocalDateTime。 |
| 3 | [ZonedDateTime atStartOfDay(ZoneId zone)](/javatime/javatime_localdate_atstartofday1.htm)根据时区规则，返回从该日期开始的最早有效时间的分区日期时间。 |
| 4 | [LocalDateTime atTime(int 小时, int 分钟)](/javatime/javatime_localdate_attime.htm)将此日期与时间相结合以创建 LocalDateTime。 |
| 5 | [LocalDateTime atTime(int 小时, int 分钟, int 秒)](/javatime/javatime_localdate_attime1.htm)将此日期与时间相结合以创建 LocalDateTime。 |
| 6 | [LocalDateTime atTime(int 小时, int 分钟, int 秒, int nanoOfSecond)](/javatime/javatime_localdate_attime2.htm)将此日期与时间相结合以创建 LocalDateTime。 |
| 7 | [LocalDateTime atTime(LocalTime 时间)](/javatime/javatime_localdate_attime3.htm)将此日期与时间相结合以创建 LocalDateTime。 |
| 8 | [OffsetDateTime atTime(OffsetTime 时间)](/javatime/javatime_localdate_attime4.htm)将此日期与偏移时间相结合以创建 OffsetDateTime。 |
| 9 | [int CompareTo(ChronoLocalDate 其他)](/javatime/javatime_localdate_compareto.htm)将此日期与另一个日期进行比较。 |
| 10 | [布尔等于（对象 obj）](/javatime/javatime_localdate_equals.htm)检查此日期是否等于另一个日期。 |
| 11 | [字符串格式（DateTimeFormatter格式化程序）](/javatime/javatime_localdate_format.htm)使用指定的格式化程序格式化该日期。 |
| 12 | [来自（TemporalAccessor 时间）的静态 LocalDate](/javatime/javatime_localdate_from.htm)从时间对象获取 LocalDate 的实例。 |
| 13 | [int get(TemporalField 字段)](/javatime/javatime_localdate_get.htm)获取此日期以来指定字段的 int 值。 |
| 14 | [IsoChronology getChronology()](/javatime/javatime_localdate_getchronology.htm)获取该日期的年表，即 ISO 日历系统。 |
| 15 | [int getDayOfMonth()](/javatime/javatime_localdate_getdayofmonth.htm)获取月份中的日期字段。 |
| 16 | [DayOfWeek getDayOfWeek()](/javatime/javatime_localdate_getdayofweek.htm)获取星期几字段，它是枚举 DayOfWeek。 |
| 17 号 | [int getDayOfYear()](/javatime/javatime_localdate_getdayofyear.htm)获取年份字段。 |
| 18 | [纪元 getEra()](/javatime/javatime_localdate_getera.htm)获取此时适用的时代。 |
| 19 | [long getLong(TemporalField 字段)](/javatime/javatime_localdate_getlong.htm)获取从此日期起指定字段的长整型值。 |
| 20 | [月份 getMonth()](/javatime/javatime_localdate_getmonth.htm)使用 Month 枚举获取年份字段。 |
| 21 | [int getMonthValue()](/javatime/javatime_localdate_getmonthvalue.htm)获取从 1 到 12 的月份字段。 |
| 22 | [int getYear()](/javatime/javatime_localdate_getyear.htm)获取年份字段。 |
| 23 | [int 哈希码()](/javatime/javatime_localdate_hashcode.htm)该日期的哈希码。 |
| 24 | [boolean isAfter(ChronoLocalDate other)](/javatime/javatime_localdate_isafter.htm)检查该日期是否晚于指定日期。 |
| 25 | [boolean isBefore(ChronoLocalDate other)](/javatime/javatime_localdate_isbefore.htm)检查此日期是否早于指定日期。 |
| 26 | [boolean isEqual(ChronoLocalDate other)](/javatime/javatime_localdate_isequal.htm)检查此日期是否等于指定日期。 |
| 27 | [布尔值 isLeapYear()](/javatime/javatime_localdate_isleapyear.htm)根据 ISO 预测日历系统规则检查该年份是否为闰年。 |
| 28 | [boolean isSupported(TemporalField 字段)](/javatime/javatime_localdate_issupported.htm)检查指定字段是否受支持。 |
| 29 | [boolean isSupported(TemporalUnit 单位)](/javatime/javatime_localdate_issupported1.htm)检查指定的单位是否受支持。 |
| 30 | [int 月份长度()](/javatime/javatime_localdate_lengthofmonth.htm)返回此日期表示的月份长度。 |
| 31 | [int lengthOfYear()](/javatime/javatime_localdate_lengthofyear.htm)返回此日期表示的年份的长度。 |
| 32 | [LocalDate minus(long amountToSubtract, TemporalUnit 单位)](/javatime/javatime_localdate_minus.htm)返回此日期的副本并减去指定的金额。 |
| 33 | [LocalDate minus(TemporalAmount amountToSubtract)](/javatime/javatime_localdate_minus1.htm)返回此日期的副本并减去指定的金额。 |
| 34 | [LocalDate minusDays(long daysToSubtract)](/javatime/javatime_localdate_minusdays.htm)返回此 LocalDate 的副本，并减去指定的天数。 |
| 35 | [LocalDate minusMonths(长月份ToSubtract)](/javatime/javatime_localdate_minusmonths.htm)返回此 LocalDate 的副本，并减去指定的月数。 |
| 36 | [LocalDate minusWeeks(long weekToSubtract)](/javatime/javatime_localdate_minusweeks.htm)返回此 LocalDate 的副本，并减去指定的周数。 |
| 37 | [LocalDate minusYears(longyearsToSubtract)](/javatime/javatime_localdate_minusyears.htm)返回此 LocalDate 的副本，并减去指定的年数。 |
| 38 | [静态 LocalDate now()](/javatime/javatime_localdate_now.htm)从默认时区的系统时钟获取当前日期。 |
| 39 | [现在静态 LocalDate（时钟）](/javatime/javatime_localdate_now1.htm)从指定时钟获取当前日期。 |
| 40 | [现在静态 LocalDate（ZoneId 区域）](/javatime/javatime_localdate_now2.htm)从指定时区的系统时钟获取当前日期。 |
| 41 | [静态 LocalDate of（int 年，int 月，int dayOfMonth）](/javatime/javatime_localdate_of.htm)从年、月、日获取 LocalDate 的实例。 |
| 42 | [静态 LocalDate of（int 年，Month 月，int dayOfMonth）](/javatime/javatime_localdate_of1.htm)从年、月、日获取 LocalDate 的实例。 |
| 43 | [静态 LocalDate ofEpochDay(long epochDay)](/javatime/javatime_localdate_ofepochday.htm)从纪元天计数获取 LocalDate 的实例。 |
| 44 | [静态 LocalDate ofYearDay(intyear,intdayOfYear)](/javatime/javatime_localdate_ofyearday.htm)从年份和年份中获取 LocalDate 的实例。 |
| 45 | [静态 LocalDate 解析（CharSequence 文本）](/javatime/javatime_localdate_parse.htm)从文本字符串（例如 2007-12-03）获取 LocalDate 的实例。 |
| 46 | [静态 LocalDate 解析（CharSequence 文本、DateTimeFormatter 格式化程序）](/javatime/javatime_localdate_parse1.htm)使用特定格式化程序从文本字符串获取 LocalDate 的实例。 |
| 47 | [LocalDate plus(long amountToAdd, TemporalUnit 单位)](/javatime/javatime_localdate_plus.htm)返回添加了指定金额的该日期的副本。 |
| 48 | [LocalDate plus(TemporalAmount amountToAdd)](/javatime/javatime_localdate_plus1.htm)返回添加了指定金额的该日期的副本。 |
| 49 | [LocalDate plusDays(long daysToAdd)](/javatime/javatime_localdate_plusdays.htm)返回此 LocalDate 的副本，并添加指定的天数。 |
| 50 | [LocalDate plusMonths(长月份ToAdd)](/javatime/javatime_localdate_plusmonths.htm)返回此 LocalDate 的副本，并添加指定的月数。 |
| 51 | [LocalDate plusWeeks(长周ToAdd)](/javatime/javatime_localdate_plusweeks.htm)返回此 LocalDate 的副本，并添加指定的周数。 |
| 52 | [LocalDate plusYears(longyearsToAdd)](/javatime/javatime_localdate_plusyears.htm)返回此 LocalDate 的副本，并添加指定的年数。 |
| 53 | [<R> R 查询(TemporalQuery<R> 查询)](/javatime/javatime_localdate_query.htm)使用指定的查询查询该日期。 |
| 54 | [ValueRange范围（TemporalField字段）](/javatime/javatime_localdate_range.htm)获取指定字段的有效值范围。 |
| 55 | [长toEpochDay()](/javatime/javatime_localdate_toepochday.htm)将此日期转换为大纪元日。 |
| 56 | [字符串转字符串()](/javatime/javatime_localdate_tostring.htm)将此日期输出为字符串，例如 2007-12-03。 |
| 57 | [截止日期（ChronoLocalDate endDateExclusive）](/javatime/javatime_localdate_until.htm)将此日期与另一个日期之间的时间段计算为期间。 |
| 58 | [长直到（Temporal endExclusive，TemporalUnit 单位）](/javatime/javatime_localdate_until1.htm)以指定单位计算距另一个日期的时间量。 |
| 59 | [LocalDate with(TemporalAdjuster 调整器)](/javatime/javatime_localdate_with.htm)返回此日期的调整后的副本。 |
| 60 | [LocalDate with(TemporalField 字段, long newValue)](/javatime/javatime_localdate_with1.htm)返回此日期的副本，并将指定字段设置为新值。 |
| 61 | [LocalDate withDayOfMonth(int dayOfMonth)](/javatime/javatime_localdate_withdayofmonth.htm)返回此 LocalDate 的副本，其中日期已更改。 |
| 62 | [LocalDate withDayOfYear(int dayOfYear)](/javatime/javatime_localdate_withdayofyear.htm)返回此 LocalDate 的副本，其中年份已更改。 |
| 63 | [本地日期和月份（int 月份）](/javatime/javatime_localdate_withmonth.htm)返回此 LocalDate 的副本，其中年份月份已更改。 |
| 64 | [LocalDate withYear(intyear)](/javatime/javatime_localdate_withyear.htm)返回此 LocalDate 的副本，其中年份已更改。 |

## 继承的方法

该类继承了以下类的方法 -

*   Java.lang.Object