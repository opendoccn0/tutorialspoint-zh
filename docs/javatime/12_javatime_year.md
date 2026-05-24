# java.time.Year 类

* * *

## 介绍

java.time.Year类表示 ISO-8601 日历系统中**的**年份，例如 2007 年。

## 类声明

**以下是java.time.Year**类的声明-

```
public final class Year
   extends Object
      implements Temporal, TemporalAdjuster, Comparable<Year>, Serializable

```

## 场地

**以下是Java.time.Period**类的字段-

*   **static int MAX_VALUE** - 支持的最大年份，'+999,999,999'。

*   **static int MIN_VALUE** - 支持的最小年份“-999,999,999”。

## 类方法

| 先生。 | 方法及说明 |
| 1 | [Temporal adjustmentInto(Temporal 时间)](/javatime/javatime_year_adjustinto.htm)将指定的时间对象调整为今年。 |
| 2 | [LocalDate atDay(int dayOfYear)](/javatime/javatime_year_atday.htm)将今年与一年中的某一天组合起来创建 LocalDate。 |
| 3 | **年月 atMon(int 月份)**将今年与一个月结合起来创建一个 YearMonth。 |
| 4 | **年月于月（月月）**将今年与一个月结合起来创建一个 YearMonth。 |
| 5 | **本地日期于月日（月日月日）**将今年与月日结合起来创建 LocalDate。 |
| 6 | [int CompareTo(其他年份)](/javatime/javatime_year_compareto.htm)将今年与另一年进行比较。 |
| 7 | [布尔值 equals(Object otherYear)](/javatime/javatime_year_equals.htm)检查今年是否等于指定的年份。 |
| 8 | [字符串格式（DateTimeFormatter格式化程序）](/javatime/javatime_year_format.htm)今年使用指定的格式化程序进行格式化。 |
| 9 | [静态年份（TemporalAmount amount）](/javatime/javatime_year_from.htm)从时间量获取 Year 的实例。 |
| 10 | [int get(TemporalField 字段)](/javatime/javatime_year_get.htm)获取今年指定字段的 int 值。 |
| 11 | [long getLong(TemporalField 字段)](/javatime/javatime_year_getlong.htm)获取所请求单位的值。 |
| 12 | [int getValue()](/javatime/javatime_year_getvalue.htm)获取年份值。 |
| 13 | [int 哈希码()](/javatime/javatime_year_hashcode.htm)今年的哈希码。 |
| 14 | [boolean isAfter(其他年份)](/javatime/javatime_year_isafter.htm)检查今年是否在指定年份之后。 |
| 15 | [布尔值 isBefore(其他年份)](/javatime/javatime_year_isbefore.htm)检查今年是否早于指定年份。 |
| 16 | [布尔值 isLeap()](/javatime/javatime_year_isleap.htm)根据 ISO 预测日历系统规则检查该年份是否为闰年。 |
| 17 号 | [boolean isLeap(长年)](/javatime/javatime_year_isleap.htm)根据 ISO 预测日历系统规则检查该年份是否为闰年。 |
| 18 | [boolean isSupported(TemporalField 字段)](/javatime/javatime_year_issupported.htm)检查指定字段是否受支持。 |
| 19 | [boolean isSupported(TemporalUnit 单位)](/javatime/javatime_year_issupported1.htm)检查指定的单位是否受支持。 |
| 20 | [boolean isValidMonthDay(MonthDay MonthDay)](/javatime/javatime_year_isvalidmonthday.htm)检查今年的月日是否有效。 |
| 21 | [整数长度()](/javatime/javatime_year_length.htm)获取今年的长度（以天为单位）。 |
| 22 | [年减(long amountToSubtract, TemporalUnit 单位)](/javatime/javatime_year_minus.htm)返回减去指定金额的今年的副本。 |
| 23 | [年减(TemporalAmount amountToSubtract)](/javatime/javatime_year_minus1.htm)返回减去指定年份后的今年的副本。 |
| 24 | [年减年(longyearsToSubtract)](/javatime/javatime_year_minusyears.htm)返回今年减去指定年份的副本。 |
| 25 | [静态年份现在()](/javatime/javatime_year_now.htm)从默认时区的系统时钟获取当前年份。 |
| 26 | [静态现在年份（时钟）](/javatime/javatime_year_now1.htm)从指定时钟获取当前年份。 |
| 27 | [静态年份（ZoneId 区域）](/javatime/javatime_year_now2.htm)从指定时区的系统时钟获取当前年份。 |
| 28 | [静态年份（int 年）](/javatime/javatime_year_of.htm)获取 Year 的实例。 |
| 29 | [静态年份解析（CharSequence 文本）](/javatime/javatime_year_parse.htm)从文本字符串（例如 2007）获取年份。 |
| 30 | [静态年份解析（CharSequence 文本、DateTimeFormatter 格式化程序）](/javatime/javatime_year_parse1.htm)使用特定格式化程序从文本字符串获取 Year 的实例。 |
| 31 | [年加(long amountToAdd, TemporalUnit 单位)](/javatime/javatime_year_plus.htm)返回添加了指定年份的今年的副本。 |
| 32 | [年加上(TemporalAmount amountToAdd)](/javatime/javatime_year_plus1.htm)返回添加了指定年份的今年的副本。 |
| 33 | **年加月（长月ToAdd）**返回添加了指定月份的今年的副本。 |
| 34 | [年加年(longyearsToAdd)](/javatime/javatime_year_plusyears.htm)返回添加了指定年份的今年的副本。 |
| 35 | [<R> R 查询(TemporalQuery<R> 查询)](/javatime/javatime_year_query.htm)今年的查询使用指定的查询。 |
| 36 | [ValueRange范围（TemporalField字段）](/javatime/javatime_year_range.htm)获取指定字段的有效值范围。 |
| 37 | [字符串转字符串()](/javatime/javatime_year_tostring.htm)将今年输出为字符串。 |
| 38 | [长直到（Temporal endExclusive，TemporalUnit 单位）](/javatime/javatime_year_until.htm)以指定单位计算距另一年的时间量。 |
| 39 | [年用(TemporalAdjuster调节器)](/javatime/javatime_year_with.htm)返回今年的调整后副本。 |

## 继承的方法

该类继承了以下类的方法 -

*   Java.lang.Object