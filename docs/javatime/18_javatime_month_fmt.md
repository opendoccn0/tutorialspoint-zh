# java.time.Month 枚举

## 介绍

`java.time.Month`枚举代表一年中的月份，例如“July”。

## 类声明

以下是`java.time.Month`枚举的声明-
```
public enum Month
   extends Enum<Month>
      implements TemporalAccessor, TemporalAdjuster
```

## 枚举常量

以下是`Java.time.Month`枚举的字段-

*   `JANUARY` - 一月份的单例实例，有 31 天。
*   `February` - 二月的单例实例，有 28 天，或者闰年有 29 天。
*   `MARCH` - 三月的单例实例，有 31 天。
*   `APRIL` - 4 月的单例实例，有 30 天。
*   `MAY` - 5 月份的单例实例，有 31 天。
*   `JUNE` - 6 月的单例实例，有 30 天。
*   `JULY` - 7 月的单例实例，有 31 天。
*   `AUGUST` - 8 月的单例实例，有 31 天。
*   `SEPTEMBER` - 9 月的单例实例，有 30 天。
*   `OCTOBER` - 10 月份的单例实例，有 31 天。
*   `NOVEMBER` - 11 月的单例实例，有 30 天。
*   `DECEMBER` - 12 月的单例实例，有 31 天。

## 枚举方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`adjustInto(Temporal temporal)`](/javatime/javatime_month_adjustinto.htm)调整指定的时间对象以使其具有与该对象相同的月份。 |
| 2 | [`firstDayOfYear(boolean leapYear)`](/javatime/javatime_month_firstdayofyear.htm)获取与本月第一天对应的一年中的某一天。 |
| 3 | [`firstMonthOfQuarter()`](/javatime/javatime_month_firstmonthofquarter.htm)获取与本季度第一个月对应的月份。 |
| 4 | [`from(TemporalAccessor temporal)`](/javatime/javatime_month_from.htm)从时间对象获取 Month 的实例。 |
| 5 | [`int get(TemporalField field)`](/javatime/javatime_month_get.htm)获取一年中该月指定字段的 int 值。 |
| 6 | [`String getDisplayName(TextStyle style, Locale locale)`](/javatime/javatime_month_getdisplayname.htm)获取文本表示形式，例如“Jan”或“December”。 |
| 7 | [`long getLong(TemporalField field)`](/javatime/javatime_month_getlong.htm)获取一年中本月指定字段的长整型值。 |
| 8 | [`int getValue()`](/javatime/javatime_month_getvalue.htm)获取一年中的月份 int 值。 |
| 9 | [`boolean isSupported(TemporalField field)`](/javatime/javatime_month_issupported.htm)检查指定字段是否受支持。 |
| 10 | [`int length(boolean leapYear)`](/javatime/javatime_month_length.htm)获取本月的长度（以天为单位）。 |
| 11 | [`int maxLength()`](/javatime/javatime_month_maxlength.htm)获取本月的最大长度（以天为单位）。 |
| 12 | [`int minLength()`](/javatime/javatime_month_minlength.htm)获取本月的最短长度（以天为单位）。 |
| 13 | [`Month minus(long months)`](/javatime/javatime_month_minus.htm)返回该月份之前指定月份数的月份。 |
| 14 | [`static Month of(int month)`](/javatime/javatime_month_of.htm)从 int 值获取 Month 的实例。 |
| 15 | [`Month plus(long months)`](/javatime/javatime_month_plus.htm)返回该月份之后指定季度数的月份。 |
| 16 | [`<R> R query(TemporalQuery<R> query)`](/javatime/javatime_month_query.htm)使用指定的查询查询此偏移量。 |
| 17 | [`ValueRange range(TemporalField field)`](/javatime/javatime_month_range.htm)获取指定字段的有效值范围。 |
| 18 | [`static Month valueOf(String name)`](/javatime/javatime_month_valueof.htm)返回具有指定名称的该类型的枚举常量。 |
| 19 | [`static Month[] values()`](/javatime/javatime_month_values.htm)返回一个包含此枚举类型常量的数组，按照声明顺序排列。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.lang.Enum`
*   `Java.lang.Object`