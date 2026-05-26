# java.time.Instant类

## 介绍

`java.time.Instant`类对时间线上的单个瞬时点进行建模。

## 类声明

以下是`java.time.Instant`类的声明：

```
public final class Instant
   extends Object
      implements Temporal, TemporalAdjuster, Comparable, Serializable 
```

## 字段

以下是`java.time.Instant`类的字段：

*   `static Instant EPOCH` - 1970-01-01T00:00:00Z 纪元瞬间的常量。
*   `static Instant MAX` - 支持的最大值，'1000000000-12-31T23:59:59.999999999Z'。
*   `static Instant MIN` - 支持的最小值，'-1000000000-01-01T00:00Z'。

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `Temporal adjustInto(Temporal temporal)` 调整指定的时间对象以具有该时刻。 |
| 2 | `OffsetDateTime atOffset(ZoneOffset offset)` 将此时刻与偏移量相结合以创建 `OffsetDateTime`。 |
| 3 | `ZonedDateTime atZone(ZoneId zone)` 将此时刻与时区相结合以创建 `ZonedDateTime`。 |
| 4 | `int compareTo(Instant otherInstant)` 将此时刻与指定时刻进行比较。 |
| 5 | `boolean equals(Object otherInstant)` 检查该时刻是否等于指定时刻。 |
| 6 | `static Instant from(TemporalAccessor temporal)` 从时间对象获取 `Instant` 的实例。 |
| 7 | `int get(TemporalField field)` 获取此时指定字段的 `int` 值。 |
| 8 | `long getEpochSecond()` 获取从 Java 纪元 1970-01-01T00:00:00Z 开始的秒数。 |
| 9 | `long getLong(TemporalField field)` 从此刻开始获取指定字段的长整型值。 |
| 10 | `int getNano()` 获取从秒开始起沿着时间线的纳秒数。 |
| 11 | `int hashCode()` 返回此时的哈希码。 |
| 12 | `boolean isAfter(Instant otherInstant)` 检查此时刻是否在指定时刻之后。 |
| 13 | `boolean isBefore(Instant otherInstant)` 检查此时刻是否在指定时刻之前。 |
| 14 | `boolean isSupported(TemporalField field)` 检查指定字段是否受支持。 |
| 15 | `boolean isSupported(TemporalUnit unit)` 检查指定的单位是否受支持。 |
| 16 | `Instant minus(long amountToSubtract, TemporalUnit unit)` 返回该时刻的副本并减去指定的金额。 |
| 17 | `Instant minus(TemporalAmount amountToSubtract)` 返回该时刻的副本并减去指定的金额。 |
| 18 | `Instant minusMillis(long millisToSubtract)` 返回该时刻的副本，并减去指定的持续时间（以毫秒为单位）。 |
| 19 | `Instant minusNanos(long nanosToSubtract)` 返回该时刻的副本，并减去指定的纳秒持续时间。 |
| 20 | `Instant minusSeconds(long secondsToSubtract)` 返回该时刻的副本，并减去指定的持续时间（以秒为单位）。 |
| 21 | `static Instant now()` 从系统时钟获取当前时刻。 |
| 22 | `static Instant now(Clock clock)` 从指定时钟获取当前时刻。 |
| 23 | `static Instant ofEpochMilli(long epochMilli)` 使用 1970-01-01T00:00:00Z 纪元的毫秒数获取 `Instant` 的实例。 |
| 24 | `static Instant ofEpochSecond(long epochSecond)` 使用 1970-01-01T00:00:00Z 纪元的秒数获取 `Instant` 的实例。 |
| 25 | `static Instant ofEpochSecond(long epochSecond, long nanoAdjustment)` 使用 1970-01-01T00:00:00Z 纪元的秒数和秒的纳秒小数部分获取 `Instant` 的实例。 |
| 26 | `static Instant parse(CharSequence text)` 从文本字符串（例如 2007-12-03T10:15:30.00Z）获取 `Instant` 的实例。 |
| 27 | `Instant plus(long amountToAdd, TemporalUnit unit)` 返回添加了指定数量的该时刻的副本。 |
| 28 | `Instant plus(TemporalAmount amountToAdd)` 返回添加了指定数量的该时刻的副本。 |
| 29 | `Instant plusMillis(long millisToAdd)` 返回该时刻的副本，并添加指定的持续时间（以毫秒为单位）。 |
| 30 | `Instant plusNanos(long nanosToAdd)` 返回该时刻的副本，并添加指定的纳秒持续时间。 |
| 31 | `Instant plusSeconds(long secondsToAdd)` 返回该时刻的副本，并添加指定的持续时间（以秒为单位）。 |
| 32 | `<R> R query(TemporalQuery<R> query)` 使用指定的查询查询当前时刻。 |
| 33 | `ValueRange range(TemporalField field)` 获取指定字段的有效值范围。 |
| 34 | `long toEpochMilli()` 将此时刻转换为从 1970-01-01T00:00:00Z 纪元开始的毫秒数。 |
| 35 | `String toString()` 使用 ISO-8601 表示形式的该时刻的字符串表示形式。 |
| 36 | `Instant truncatedTo(TemporalUnit unit)` 返回此 `Instant` 的副本，截断为指定单位。 |
| 37 | `long until(Temporal endExclusive, TemporalUnit unit)` 以指定单位计算距另一时刻的时间量。 |
| 38 | `Instant with(TemporalAdjuster adjuster)` 返回该时刻的调整后的副本。 |
| 39 | `Instant with(TemporalField field, long newValue)` 返回该时刻的副本，并将指定字段设置为新值。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.lang.Object`