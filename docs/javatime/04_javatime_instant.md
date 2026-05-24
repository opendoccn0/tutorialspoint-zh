# java.time.Instant类

* * *

## 介绍

**java.time.Instant**类对时间线上的单个瞬时点进行建模。

## 类声明

**以下是java.time.Instant**类的声明-

```
public final class Instant
   extends Object
      implements Temporal, TemporalAdjuster, Comparable, Serializable 
```

## 场地

*   **以下是Java.time.Instant**类的字段-

*   **static Instant EPOCH** - 1970-01-01T00:00:00Z 纪元瞬间的常量。

*   **static Instant MAX** - 支持的最大值，'1000000000-12-31T23:59:59.999999999Z'。

*   **static Instant MIN** - 支持的最小值，'-1000000000-01-01T00:00Z'。

## 类方法

| 先生。 | 方法及说明 |
| 1 | [Temporal adjustmentInto(Temporal 时间)](/javatime/javatime_instant_adjustinto.htm)调整指定的时间对象以具有该时刻。 |
| 2 | [OffsetDateTime atOffset(ZoneOffset 偏移量)](/javatime/javatime_instant_atoffset.htm)将此时刻与偏移量相结合以创建 OffsetDateTime。 |
| 3 | [ZonedDateTime atZone(ZoneId zone)](/javatime/javatime_instant_atzone.htm)将此时刻与时区相结合以创建 ZonedDateTime。 |
| 4 | [int CompareTo(Instant otherInstant)](/javatime/javatime_instant_compareto.htm)将此时刻与指定时刻进行比较。 |
| 5 | [布尔等于（对象 otherInstant）](/javatime/javatime_instant_equals.htm)检查该时刻是否等于指定时刻。 |
| 6 | [静态即时来自（TemporalAccessor 时间）](/javatime/javatime_instant_from.htm)从时间对象获取 Instant 的实例。 |
| 7 | [int get(TemporalField 字段)](/javatime/javatime_instant_get.htm)获取此时指定字段的 int 值。 |
| 8 | [长 getEpochSecond()](/javatime/javatime_instant_getepochsecond.htm)获取从 Java 纪元 1970-01-01T00:00:00Z 开始的秒数。 |
| 9 | [long getLong(TemporalField 字段)](/javatime/javatime_instant_getlong.htm)从此刻开始获取指定字段的长整型值。 |
| 10 | [int getNano()](/javatime/javatime_instant_getnano.htm)获取从秒开始起沿着时间线的纳秒数。 |
| 11 | [int 哈希码()](/javatime/javatime_instant_hashcode.htm)返回此时的哈希码。 |
| 12 | [boolean isAfter(Instant otherInstant)](/javatime/javatime_instant_isafter.htm)检查此时刻是否在指定时刻之后。 |
| 13 | [布尔值 isBefore(Instant otherInstant)](/javatime/javatime_instant_isbefore.htm)检查此时刻是否在指定时刻之前。 |
| 14 | [boolean isSupported(TemporalField 字段)](/javatime/javatime_instant_issupported.htm)检查指定字段是否受支持。 |
| 15 | [boolean isSupported(TemporalUnit 单位)](/javatime/javatime_instant_issupported1.htm)检查指定的单位是否受支持。 |
| 16 | [即时减(long amountToSubtract, TemporalUnit 单位)](/javatime/javatime_instant_minus.htm)返回该时刻的副本并减去指定的金额。 |
| 17 号 | [即时减去(TemporalAmount amountToSubtract)](/javatime/javatime_instant_minus1.htm)返回该时刻的副本并减去指定的金额。 |
| 18 | [即时减去Millis(long millisToSubtract)](/javatime/javatime_instant_minusmillis.htm)返回该时刻的副本，并减去指定的持续时间（以毫秒为单位）。 |
| 19 | [即时减Nanos(长nanosToSubtract)](/javatime/javatime_instant_minusnanos.htm)返回该时刻的副本，并减去指定的纳秒持续时间。 |
| 20 | [即时减秒(长秒数减去)](/javatime/javatime_instant_minusseconds.htm)返回该时刻的副本，并减去指定的持续时间（以秒为单位）。 |
| 21 | [静态立即立即()](/javatime/javatime_instant_now.htm)从系统时钟获取当前时刻。 |
| 22 | [静态即时（时钟时钟）](/javatime/javatime_instant_now1.htm)从指定时钟获取当前时刻。 |
| 23 | [静态瞬时 ofEpochMilli(long epochMilli)](/javatime/javatime_instant_ofepochmilli.htm)使用 1970-01-01T00:00:00Z 纪元的毫秒数获取 Instant 的实例。 |
| 24 | [静态瞬时 ofEpochSecond(long epochSecond)](/javatime/javatime_instant_ofepochsecond.htm)使用 1970-01-01T00:00:00Z 纪元的秒数​​获取 Instant 的实例。 |
| 25 | [静态瞬时 ofEpochSecond(长 epochSecond, 长 nanoAdjustment)](/javatime/javatime_instant_ofepochsecond1.htm)使用 1970-01-01T00:00:00Z 纪元的秒数​​和秒的纳秒小数部分获取 Instant 的实例。 |
| 26 | [静态即时解析（CharSequence文本）](/javatime/javatime_instant_parse.htm)从文本字符串（例如 2007-12-03T10:15:30.00Z）获取 Instant 的实例。 |
| 27 | [即时加法(long amountToAdd, TemporalUnit 单位)](/javatime/javatime_instant_plus.htm)返回添加了指定数量的该时刻的副本。 |
| 28 | [即时加(TemporalAmount amountToAdd)](/javatime/javatime_instant_plus1.htm)返回添加了指定数量的该时刻的副本。 |
| 29 | [即时plusMillis(long millisToAdd)](/javatime/javatime_instant_plusmillis.htm)返回该时刻的副本，并添加指定的持续时间（以毫秒为单位）。 |
| 30 | [即时plusNanos(长nanosToAdd)](/javatime/javatime_instant_plusnanos.htm)返回该时刻的副本，并添加指定的纳秒持续时间。 |
| 31 | [即时plusSeconds(长秒数添加)](/javatime/javatime_instant_plusseconds.htm)返回该时刻的副本，并添加指定的持续时间（以秒为单位）。 |
| 32 | [<r>R 查询（时间查询<r>询问）</r></r>](/javatime/javatime_instant_query.htm)使用指定的查询查询当前时刻。 |
| 33 | [ValueRange范围（TemporalField字段）](/javatime/javatime_instant_range.htm)获取指定字段的有效值范围。 |
| 34 | [长 toEpochMilli()](/javatime/javatime_instant_toepochmilli.htm)将此时刻转换为从 1970-01-01T00:00:00Z 纪元开始的毫秒数。 |
| 35 | [字符串转字符串()](/javatime/javatime_instant_tostring.htm)使用 ISO-8601 表示形式的该时刻的字符串表示形式。 |
| 36 | [即时 truncatedTo(TemporalUnit 单位)](/javatime/javatime_instant_truncatedto.htm)返回此 Instant 的副本，截断为指定单位。 |
| 37 | [长直到（Temporal endExclusive，TemporalUnit 单位）](/javatime/javatime_instant_until.htm)以指定单位计算距另一时刻的时间量。 |
| 38 | [即时配(TemporalAdjuster调节器)](/javatime/javatime_instant_with.htm)返回该时刻的调整后的副本。 |
| 39 | [即时 with(TemporalField 字段, long newValue)](/javatime/javatime_instant_with1.htm)返回该时刻的副本，并将指定字段设置为新值。 |

## 继承的方法

该类继承了以下类的方法 -

*   Java.lang.Object