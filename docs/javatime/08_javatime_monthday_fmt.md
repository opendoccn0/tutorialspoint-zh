# java.time.MonthDay 类

## 介绍

`java.time.MonthDay`类表示 ISO-8601 日历系统中的月日，例如`--12-03`。

## 类声明

以下是`java.time.MonthDay`类的声明：

```
public final class MonthDay
   extends Object
      implements TemporalAccessor, TemporalAdjuster, Comparable<MonthDay>, Serializable
```

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`adjustInto(Temporal temporal)`](/javatime/javatime_monthday_adjustinto.htm) 调整指定的时间对象以具有本月的日期。 |
| 2 | [`atYear(int year)`](/javatime/javatime_monthday_atyear.htm) 将本月日与年份相结合以创建`LocalDate`。 |
| 3 | [`compareTo(MonthDay other)`](/javatime/javatime_monthday_compareto.htm) 将此月的某一天与另一个月的某一天进行比较。 |
| 4 | [`equals(Object obj)`](/javatime/javatime_monthday_equals.htm) 检查这个月的某一天是否等于另一个月的某一天。 |
| 5 | [`format(DateTimeFormatter formatter)`](/javatime/javatime_monthday_format.htm) 使用指定的格式化程序格式化本月的日期。 |
| 6 | [`static MonthDay from(TemporalAccessor temporal)`](/javatime/javatime_monthday_from.htm) 从临时对象获取`MonthDay`的实例。 |
| 7 | [`get(TemporalField field)`](/javatime/javatime_monthday_get.htm) 获取本月日指定字段的`int`值。 |
| 8 | [`getDayOfMonth()`](/javatime/javatime_monthday_getdayofmonth.htm) 获取月份中的日期字段。 |
| 9 | [`getLong(TemporalField field)`](/javatime/javatime_monthday_getlong.htm) 获取从此时起指定字段的长整型值。 |
| 10 | [`getMonth()`](/javatime/javatime_monthday_getmonth.htm) 使用`Month`枚举获取年份字段。 |
| 11 | [`getMonthValue()`](/javatime/javatime_monthday_getmonthvalue.htm) 获取从 1 到 12 的月份字段。 |
| 12 | [`hashCode()`](/javatime/javatime_monthday_hashcode.htm) 当月某日的哈希码。 |
| 13 | [`isAfter(MonthDay other)`](/javatime/javatime_monthday_isafter.htm) 检查该月日是否在指定月日之后。 |
| 14 | [`isBefore(MonthDay other)`](/javatime/javatime_monthday_isbefore.htm) 检查该月日是否在指定月日之前。 |
| 15 | [`isSupported(TemporalField field)`](/javatime/javatime_monthday_issupported.htm) 检查指定字段是否受支持。 |
| 16 | [`isSupported(TemporalUnit unit)`](/javatime/javatime_monthday_issupported1.htm) 检查指定的单位是否受支持。 |
| 17 | [`isValidYear(int year)`](/javatime/javatime_monthday_isvalidyear.htm) 检查该年份对于本月的日期是否有效。 |
| 18 | [`static MonthDay now()`](/javatime/javatime_monthday_now.htm) 从默认时区的系统时钟获取当前时间。 |
| 19 | [`static MonthDay now(Clock clock)`](/javatime/javatime_monthday_now1.htm) 从指定时钟获取当前时间。 |
| 20 | [`static MonthDay now(ZoneId zone)`](/javatime/javatime_monthday_now2.htm) 从系统时钟获取指定时区的当前时间。 |
| 21 | [`static MonthDay of(int month, int dayOfMonth)`](/javatime/javatime_monthday_of.htm) 获取`MonthDay`的实例。 |
| 22 | [`static MonthDay of(Month month, int dayOfMonth)`](/javatime/javatime_monthday_of1.htm) 获取`MonthDay`的实例。 |
| 23 | [`static MonthDay parse(CharSequence text)`](/javatime/javatime_monthday_parse.htm) 从文本字符串（例如`--12-03`）获取`MonthDay`的实例。 |
| 24 | [`static MonthDay parse(CharSequence text, DateTimeFormatter formatter)`](/javatime/javatime_monthday_parse1.htm) 使用特定格式化程序从文本字符串获取`MonthDay`的实例。 |
| 25 | [`<R> R query(TemporalQuery<R> query)`](/javatime/javatime_monthday_query.htm) 这次使用指定的查询进行查询。 |
| 26 | [`range(TemporalField field)`](/javatime/javatime_monthday_range.htm) 获取指定字段的有效值范围。 |
| 27 | [`toString()`](/javatime/javatime_monthday_tostring.htm) 将此日期输出为字符串，例如`--12-03`。 |
| 28 | [`with(Month month)`](/javatime/javatime_monthday_with.htm) 返回此`MonthDay`的副本，其中年份月份已更改。 |
| 29 | [`withDayOfMonth(int dayOfMonth)`](/javatime/javatime_monthday_withdayofmonth.htm) 返回此`MonthDay`的副本，其中日期已更改。 |
| 30 | [`withMonth(int month)`](/javatime/javatime_monthday_withmonth.htm) 返回此`MonthDay`的副本，其中年份月份已更改。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.Object`