# java.time.YearMonth 类

## 介绍

`java.time.YearMonth`类表示 ISO-8601 日历系统中的年月，例如 2007-12。

## 类声明

以下是`java.time.YearMonth`类的声明：

```
public final class YearMonth
   extends Object
      implements Temporal, TemporalAdjuster, Comparable<YearMonth>, Serializable
```

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`adjustInto(Temporal temporal)`](/javatime/javatime_yearmonth_adjustinto.htm) 调整指定的时间对象以具有今年月份。 |
| 2 | [`atDay(int dayOfMonth)`](/javatime/javatime_yearmonth_atday.htm) 将今年月份与月份中的某一天组合起来创建`LocalDate`。 |
| 3 | [`atEndOfMonth()`](/javatime/javatime_yearmonth_atendofmonth.htm) 返回月底的`LocalDate`。 |
| 4 | [`compareTo(YearMonth other)`](/javatime/javatime_yearmonth_compareto.htm) 将本年月份与另一个年月进行比较。 |
| 5 | [`equals(Object otherYearMonth)`](/javatime/javatime_yearmonth_equals.htm) 检查此`YearMonth`是否等于指定的`YearMonth`。 |
| 6 | [`format(DateTimeFormatter formatter)`](/javatime/javatime_yearmonth_format.htm) 使用指定的格式化程序格式化今年月份。 |
| 7 | [`static YearMonth from(TemporalAmount amount)`](/javatime/javatime_yearmonth_from.htm) 从时间量获取`YearMonth`的实例。 |
| 8 | [`get(TemporalField field)`](/javatime/javatime_yearmonth_get.htm) 获取今年月份中指定字段的`int`值。 |
| 9 | [`getLong(TemporalField field)`](/javatime/javatime_yearmonth_getlong.htm) 获取所请求单位的值。 |
| 10 | [`getMonth()`](/javatime/javatime_yearmonth_getmonth.htm) 使用`Month`枚举获取年份字段。 |
| 11 | [`getMonthValue()`](/javatime/javatime_yearmonth_getmonthvalue.htm) 获取从 1 到 12 的月份字段。 |
| 12 | [`getYear()`](/javatime/javatime_yearmonth_getyear.htm) 获取年份字段。 |
| 13 | [`hashCode()`](/javatime/javatime_yearmonth_hashcode.htm) 今年`YearMonth`的哈希码。 |
| 14 | [`isAfter(YearMonth other)`](/javatime/javatime_yearmonth_isafter.htm) 检查该年月是否在指定年月之后。 |
| 15 | [`isBefore(YearMonth other)`](/javatime/javatime_yearmonth_isbefore.htm) 检查该年月是否早于指定的年月。 |
| 16 | [`isLeapYear()`](/javatime/javatime_yearmonth_isleapyear.htm) 根据 ISO 预测日历系统规则检查该年份是否为闰年。 |
| 17 | [`isLeap(long year)`](/javatime/javatime_yearmonth_isleap.htm) 根据 ISO 预测日历系统规则检查该年份是否为闰年。 |
| 18 | [`isSupported(TemporalField field)`](/javatime/javatime_yearmonth_issupported.htm) 检查指定字段是否受支持。 |
| 19 | [`isSupported(TemporalUnit unit)`](/javatime/javatime_yearmonth_issupported1.htm) 检查指定的单位是否受支持。 |
| 20 | [`isValidDay(int dayOfMonth)`](/javatime/javatime_yearmonth_isvalidday.htm) 检查该月的日期对于今年的月份是否有效。 |
| 21 | [`lengthOfMonth()`](/javatime/javatime_yearmonth_lengthofmonth.htm) 返回月份的长度，考虑到年份。 |
| 22 | [`lengthOfYear()`](/javatime/javatime_yearmonth_lengthofyear.htm) 返回年份的长度。 |
| 23 | [`minus(long amountToSubtract, TemporalUnit unit)`](/javatime/javatime_yearmonth_minus.htm) 返回减去指定金额的今年的副本。 |
| 24 | [`minus(TemporalAmount amountToSubtract)`](/javatime/javatime_yearmonth_minus1.htm) 返回此`YearMonth`的副本，并减去指定的`YearMonth`。 |
| 25 | [`minusMonths(long monthsToSubtract)`](/javatime/javatime_yearmonth_minusmonths.htm) 返回此`YearMonth`的副本并减去指定月份。 |
| 26 | [`minusYears(long yearsToSubtract)`](/javatime/javatime_yearmonth_minusyears.htm) 返回此`YearMonth`的副本，并减去指定年份。 |
| 27 | [`static YearMonth now()`](/javatime/javatime_yearmonth_now.htm) 从默认时区的系统时钟获取当前年月。 |
| 28 | [`static YearMonth now(Clock clock)`](/javatime/javatime_yearmonth_now1.htm) 从指定时钟获取当前年月。 |
| 29 | [`static YearMonth now(ZoneId zone)`](/javatime/javatime_yearmonth_now2.htm) 从指定时区的系统时钟获取当前年月。 |
| 30 | [`static YearMonth of(int year, int month)`](/javatime/javatime_yearmonth_of.htm) 从年份和月份获取`YearMonth`的实例。 |
| 31 | [`static YearMonth of(int year, Month month)`](/javatime/javatime_yearmonth_of1.htm) 从年份和月份获取`YearMonth`的实例。 |
| 32 | [`static YearMonth parse(CharSequence text)`](/javatime/javatime_yearmonth_parse.htm) 从文本字符串（例如 2007-12）获取`YearMonth`。 |
| 33 | [`static YearMonth parse(CharSequence text, DateTimeFormatter formatter)`](/javatime/javatime_yearmonth_parse1.htm) 使用特定格式化程序从文本字符串获取`YearMonth`的实例。 |
| 34 | [`plus(long amountToAdd, TemporalUnit unit)`](/javatime/javatime_yearmonth_plus.htm) 返回添加了指定`YearMonth`的此`YearMonth`的副本。 |
| 35 | [`plus(TemporalAmount amountToAdd)`](/javatime/javatime_yearmonth_plus1.htm) 返回添加了指定`YearMonth`的此`YearMonth`的副本。 |
| 36 | [`plusMonths(long monthsToAdd)`](/javatime/javatime_yearmonth_plusmonths.htm) 返回添加了指定月份的`YearMonth`的副本。 |
| 37 | [`plusYears(long yearsToAdd)`](/javatime/javatime_yearmonth_plusyears.htm) 返回添加了指定年份的此`YearMonth`的副本。 |
| 38 | [`<R> R query(TemporalQuery<R> query)`](/javatime/javatime_yearmonth_query.htm) 使用指定的查询查询今年月份。 |
| 39 | [`range(TemporalField field)`](/javatime/javatime_yearmonth_range.htm) 获取指定字段的有效值范围。 |
| 40 | [`toString()`](/javatime/javatime_yearmonth_tostring.htm) 将今年月份输出为字符串。 |
| 41 | [`until(Temporal endExclusive, TemporalUnit unit)`](/javatime/javatime_yearmonth_until.htm) 以指定单位计算距下一个年月的时间量。 |
| 42 | [`with(TemporalAdjuster adjuster)`](/javatime/javatime_yearmonth_with.htm) 返回今年月份的调整后副本。 |
| 43 | [`with(TemporalField field, long newValue)`](/javatime/javatime_yearmonth_with1.htm) 返回今年月份的副本，并将指定字段设置为新值。 |
| 44 | [`withMonth(int month)`](/javatime/javatime_yearmonth_withmonth.htm) 返回此`YearMonth`的副本，其中年份月份已更改。 |
| 45 | [`withYear(int year)`](/javatime/javatime_yearmonth_withyear.htm) 返回更改了年份的`YearMonth`的副本。 |

## 继承的方法

该类继承了以下类的方法：

* `java.lang.Object`