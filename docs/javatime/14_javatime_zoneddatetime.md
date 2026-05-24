# java.time.ZonedDateTime 类

* * *

## 介绍

java.time.ZonedDateTime类表示带有 ISO-8601 日历系统中时区**的**日期时间，例如 2007-12-03T10:15:30+01:00 Europe/Paris。

## 类声明

**以下是java.time.ZonedDateTime**类的声明-

```
public final class ZonedDateTime
   extends Object
      implements Temporal, ChronoZonedDateTime<LocalDate>, Serializable

```

## 类方法

| 先生。 | 方法及说明 |
| 1 | [布尔等于（对象 obj）](/javatime/javatime_zoneddatetime_equals.htm)检查此日期时间是否等于另一个日期时间。 |
| 2 | [字符串格式（DateTimeFormatter格式化程序）](/javatime/javatime_zoneddatetime_format.htm)使用指定的格式化程序格式化该日期时间。 |
| 3 | [来自（TemporalAccessor 时间）的静态 ZonedDateTime](/javatime/javatime_zoneddatetime_from.htm)从时间对象获取 ZonedDateTime 的实例。 |
| 4 | [int get(TemporalField 字段)](/javatime/javatime_zoneddatetime_get.htm)获取此日期时间中指定字段的 int 值。 |
| 5 | [int getDayOfMonth()](/javatime/javatime_zoneddatetime_getdayofmonth.htm)获取月份中的日期字段。 |
| 6 | [DayOfWeek getDayOfWeek()](/javatime/javatime_zoneddatetime_getdayofweek.htm)获取星期几字段，它是枚举 DayOfWeek。 |
| 7 | [int getDayOfYear()](/javatime/javatime_zoneddatetime_getdayofyear.htm)获取年份字段。 |
| 8 | [int getHour()](/javatime/javatime_zoneddatetime_gethour.htm)获取一天中的小时字段。 |
| 9 | [long getLong(TemporalField 字段)](/javatime/javatime_zoneddatetime_getlong.htm)获取此日期时间中指定字段的长整型值。 |
| 10 | [月份 getMinute()](/javatime/javatime_zoneddatetime_getminute.htm)获取分钟字段。 |
| 11 | [月份 getMonth()](/javatime/javatime_zoneddatetime_getmonth.htm)使用 Month 枚举获取年份字段。 |
| 12 | [int getMonthValue()](/javatime/javatime_zoneddatetime_getmonthvalue.htm)获取从 1 到 12 的月份字段。 |
| 13 | [int getNano()](/javatime/javatime_zoneddatetime_getnano.htm)获取纳秒级字段。 |
| 14 | [ZoneOffset getOffset()](/javatime/javatime_zoneddatetime_getoffset.htm)获取区域偏移量，例如“+01:00”。 |
| 15 | [int getSecond()](/javatime/javatime_zoneddatetime_getsecond.htm)获取第二分钟字段。 |
| 16 | [int getYear()](/javatime/javatime_zoneddatetime_getyear.htm)获取年份字段。 |
| 17 号 | [ZoneId getZone()](/javatime/javatime_zoneddatetime_getzone.htm)获取时区，例如“欧洲/巴黎”。 |
| 18 | [int 哈希码()](/javatime/javatime_zoneddatetime_hashcode.htm)该日期时间的哈希码。 |
| 19 | [boolean isSupported(TemporalField 字段)](/javatime/javatime_zoneddatetime_issupported.htm)检查指定字段是否受支持。 |
| 20 | [boolean isSupported(TemporalUnit 单位)](/javatime/javatime_zoneddatetime_issupported1.htm)检查指定的单位是否受支持。 |
| 21 | [ZonedDateTime minus(long amountToSubtract, TemporalUnit 单位)](/javatime/javatime_zoneddatetime_minus.htm)返回此日期时间的副本并减去指定的金额。 |
| 22 | [ZonedDateTime minus(TemporalAmount amountToSubtract)](/javatime/javatime_zoneddatetime_minus1.htm)返回此日期时间的副本并减去指定的金额。 |
| 23 | [ZonedDateTime minusDays(long daysToSubtract)](/javatime/javatime_zoneddatetime_minusdays.htm)返回此 ZonedDateTime 的副本，并减去指定的天数。 |
| 24 | [ZonedDateTime minusHours(长小时ToSubtract)](/javatime/javatime_zoneddatetime_minushours.htm)返回此 ZonedDateTime 的副本，并减去指定的小时数。 |
| 25 | [ZonedDateTime minusMinutes(长分钟ToSubtract)](/javatime/javatime_zoneddatetime_minusminutes.htm)返回此 ZonedDateTime 的副本，并减去指定的分钟数。 |
| 26 | [ZonedDateTime minusMonths(长月数减去)](/javatime/javatime_zoneddatetime_minusmonths.htm)返回此 ZonedDateTime 的副本，并减去指定的月数。 |
| 27 | [ZonedDateTime minusNanos(长纳秒)](/javatime/javatime_zoneddatetime_minusnanos.htm)返回此 ZonedDateTime 的副本，并减去指定的纳秒数。 |
| 28 | [ZonedDateTime minusSeconds(长秒)](/javatime/javatime_zoneddatetime_minusseconds.htm)返回此 ZonedDateTime 的副本，并减去指定的秒数。 |
| 29 | [ZonedDateTime minusWeeks(long weekToSubtract)](/javatime/javatime_zoneddatetime_minusweeks.htm)返回此 ZonedDateTime 的副本，并减去指定的周数。 |
| 30 | [ZonedDateTime minusYears(longyearsToSubtract)](/javatime/javatime_zoneddatetime_minusyears.htm)返回此 ZonedDateTime 的副本，并减去指定的年数。 |
| 31 | [静态 ZonedDateTime now()](/javatime/javatime_zoneddatetime_now.htm)从默认时区的系统时钟获取当前日期时间。 |
| 32 | [现在静态 ZonedDateTime（时钟）](/javatime/javatime_zoneddatetime_now1.htm)从指定时钟获取当前日期时间。 |
| 33 | [现在静态 ZonedDateTime（ZoneId 区域）](/javatime/javatime_zoneddatetime_now2.htm)从指定时区的系统时钟获取当前日期时间。 |
| 34 | [静态 ZonedDateTime of(int 年、int 月、int dayOfMonth、int 小时、int 分钟、int 秒、int nanoOfSecond、ZoneId 区域)](/javatime/javatime_zoneddatetime_of.htm)从年、月、日、小时、分钟、秒、纳秒和时区获取 ZonedDateTime 的实例。 |
| 35 | [静态 ZonedDateTime of(LocalDate 日期、LocalTime 时间、ZoneId 区域)](/javatime/javatime_zoneddatetime_of1.htm)从日期和时间获取 ZonedDateTime 的实例。 |
| 36 | [静态 ZonedDateTime of（LocalDateTime 日期，ZoneId 区域）](/javatime/javatime_zoneddatetime_of2.htm)从本地日期时间获取 ZonedDateTime 的实例。 |
| 37 | [static ZonedDateTime ofInstant（即时即时，ZoneId 区域）](/javatime/javatime_zoneddatetime_ofinstant.htm)从 Instant 和区域 ID 获取 ZonedDateTime 的实例。 |
| 38 | [static ZonedDateTime ofInstant(LocalDateTime localDateTime, ZoneOffset 偏移量, ZoneId 区域)](/javatime/javatime_zoneddatetime_ofinstant1.htm)从通过组合本地日期时间和偏移量形成的瞬间获取 ZonedDateTime 的实例。 |
| 39 | [static ZonedDateTime ofLocal(LocalDateTime localDateTime, ZoneId zone, ZoneOffset PreferredOffset)](/javatime/javatime_zoneddatetime_oflocal.htm)如果可能，使用首选偏移量从本地日期时间获取 ZonedDateTime 的实例。 |
| 40 | [static ZonedDateTime ofStrict(LocalDateTime localDateTime, ZoneOffset 偏移量, ZoneId 区域)](/javatime/javatime_zoneddatetime_ofstrict.htm)获取严格验证本地日期时间、偏移量和区域 ID 组合的 ZonedDateTime 实例。 |
| 41 | [静态 ZonedDateTime 解析（CharSequence 文本）](/javatime/javatime_zoneddatetime_parse.htm)从文本字符串（例如 2007-12-03T10:15:30+01:00[Europe/Paris]）获取 ZonedDateTime 的实例。 |
| 42 | [静态 ZonedDateTime 解析（CharSequence 文本，DateTimeFormatter 格式化程序）](/javatime/javatime_zoneddatetime_parse1.htm)使用特定格式化程序从文本字符串获取 ZonedDateTime 的实例。 |
| 43 | [ZonedDateTime plus(long amountToAdd, TemporalUnit 单位)](/javatime/javatime_zoneddatetime_plus.htm)返回此日期时间的副本，并添加指定的金额。 |
| 44 | [ZonedDateTime plus(TemporalAmount amountToAdd)](/javatime/javatime_zoneddatetime_plus1.htm)返回此日期时间的副本，并添加指定的金额。 |
| 45 | [ZonedDateTime plusDays(long daysToAdd)](/javatime/javatime_zoneddatetime_plusdays.htm)返回此 ZonedDateTime 的副本，并添加指定的天数。 |
| 46 | [ZonedDateTime plusHours(长小时ToAdd)](/javatime/javatime_zoneddatetime_plushours.htm)返回此 ZonedDateTime 的副本，并添加指定的小时数。 |
| 47 | [ZonedDateTime plusMinutes(长分钟ToAdd)](/javatime/javatime_zoneddatetime_plusminutes.htm)返回此 ZonedDateTime 的副本，并添加指定的分钟数。 |
| 48 | [ZonedDateTime plusMonths(长月份ToAdd)](/javatime/javatime_zoneddatetime_plusmonths.htm)返回此 ZonedDateTime 的副本，并添加指定的月数。 |
| 49 | [ZonedDateTime plusNanos（长纳秒）](/javatime/javatime_zoneddatetime_plusnanos.htm)返回此 ZonedDateTime 的副本，并添加指定的纳秒数。 |
| 50 | [ZonedDateTime plusSeconds(长秒)](/javatime/javatime_zoneddatetime_plusseconds.htm)返回此 ZonedDateTime 的副本，并添加指定的秒数。 |
| 51 | [ZonedDateTime plusWeeks(long weekToAdd)](/javatime/javatime_zoneddatetime_plusweeks.htm)返回此 ZonedDateTime 的副本，并添加指定的周数。 |
| 52 | [ZonedDateTime plusYears(longyearsToAdd)](/javatime/javatime_zoneddatetime_plusyears.htm)返回此 ZonedDateTime 的副本，并添加指定的年数。 |
| 53 | [<R> R 查询(TemporalQuery<R> 查询)](/javatime/javatime_zoneddatetime_query.htm)使用指定的查询查询此日期时间。 |
| 54 | [ValueRange范围（TemporalField字段）](/javatime/javatime_zoneddatetime_range.htm)获取指定字段的有效值范围。 |
| 55 | [本地日期到本地日期()](/javatime/javatime_zoneddatetime_tolocaldate.htm)获取此日期时间的 LocalDate 部分。 |
| 56 | [本地时间 to 本地时间()](/javatime/javatime_zoneddatetime_tolocaltime.htm)获取此日期时间的 LocalTime 部分。 |
| 57 | [OffsetDateTime toOffsetDateTime()](/javatime/javatime_zoneddatetime_tooffsetdatetime.htm)将此日期时间转换为 OffsetDateTime。 |
| 58 | [字符串转字符串()](/javatime/javatime_zoneddatetime_tostring.htm)将此日期输出为字符串，例如 2007-12-03T10:15:30+01:00[Europe/Paris]。 |
| 59 | [ZonedDateTime truncatedTo（TemporalUnit 单位）](/javatime/javatime_zoneddatetime_truncatedto.htm)返回此 ZonedDateTime 的副本，其中时间被截断。 |
| 60 | [长直到（Temporal endExclusive，TemporalUnit 单位）](/javatime/javatime_zoneddatetime_until.htm)按照指定单位计算距另一个日期时间的时间量。 |
| 61 | [ZonedDateTime with(TemporalAdjuster 调整器)](/javatime/javatime_zoneddatetime_with.htm)返回此日期时间的调整后的副本。 |
| 62 | [ZonedDateTime with(TemporalField 字段, long newValue)](/javatime/javatime_zoneddatetime_with1.htm)返回此日期时间的副本，并将指定字段设置为新值。 |
| 63 | [ZonedDateTime withDayOfMonth(int dayOfMonth)](/javatime/javatime_zoneddatetime_withdayofmonth.htm)返回此 ZonedDateTime 的副本，其中日期已更改。 |
| 64 | [ZonedDateTime withDayOfYear(int dayOfYear)](/javatime/javatime_zoneddatetime_withdayofyear.htm)返回此 ZonedDateTime 的副本，其中年份已更改。 |
| 65 | [ZonedDateTime withEarlierOffsetAtOverlap()](/javatime/javatime_zoneddatetime_withearlieroffsetatoverlap.htm)返回此日期时间的副本，将区域偏移量更改为本地时间线重叠处的两个有效偏移量中较早的一个。 |
| 66 | [ZonedDateTime withFixedOffsetZone()](/javatime/javatime_zoneddatetime_withfixedoffsetzone.htm)返回此日期时间的副本，并将区域 ID 设置为偏移量。 |
| 67 | [ZonedDateTime withHour(int hour)](/javatime/javatime_zoneddatetime_withhour.htm)返回此 ZonedDateTime 的副本，其中更改了一天中的小时。 |
| 68 | [ZonedDateTime withLaterOffsetAtOverlap()](/javatime/javatime_zoneddatetime_withlateroffsetatoverlap.htm)返回此日期时间的副本，将区域偏移量更改为本地时间线重叠处的两个有效偏移量中较晚的一个。 |
| 69 | [ZonedDateTime withMinute(int 分钟)](/javatime/javatime_zoneddatetime_withminute.htm)返回此 ZonedDateTime 的副本，并更改​​小时的分钟数。 |
| 70 | [带月份的分区日期时间（int 月份）](/javatime/javatime_zoneddatetime_withmonth.htm)返回此 ZonedDateTime 的副本，其中年份月份已更改。 |
| 71 | [ZonedDateTime withNano(int nanoOfSecond)](/javatime/javatime_zoneddatetime_withnano.htm)返回此 ZonedDateTime 的副本，并更改​​纳秒级。 |
| 72 | [ZonedDateTime withSecond(int 秒)](/javatime/javatime_zoneddatetime_withsecond.htm)返回此 ZonedDateTime 的副本，并更改​​分钟秒数。 |
| 73 | [ZonedDateTime withYear(intyear)](/javatime/javatime_zoneddatetime_withyear.htm)返回此 ZonedDateTime 的副本，其中年份已更改。 |
| 74 | [ZonedDateTime withZoneSameInstant(ZoneId zone)](/javatime/javatime_zoneddatetime_withzonesameinstant.htm)返回此日期时间的副本，具有不同的时区，保留即时。 |
| 75 | [ZonedDateTime withZoneSameLocal(ZoneId zone)](/javatime/javatime_zoneddatetime_withzonesamelocal.htm)返回具有不同时区的该日期时间的副本，如果可能，保留本地日期时间。 |

## 继承的方法

该类继承了以下类的方法 -

*   Java.lang.Object