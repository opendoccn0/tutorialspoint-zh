# java.time.Clock 类

## 介绍

`java.time.Clock`类使用时区提供对当前时刻、日期和时间的访问。

## 类声明

以下是`java.io.Clock`类的声明-

```
public abstract class Clock
   extends Object
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | **受保护的**`Clock()`这将创建一个时钟。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`equals(Object obj)`](/javatime/javatime_clock_equals.htm)此方法检查该时钟是否等于另一个时钟。 |
| 2 | [`static Clock fixed(Instant fixedInstant, ZoneId zone)`](/javatime/javatime_clock_fixed.htm)此方法获得始终返回同一时刻的时钟。 |
| 3 | [`abstract ZoneId getZone()`](/javatime/javatime_clock_getzone.htm)此方法获取用于创建日期和时间的时区。 |
| 4 | [`int hashCode()`](/javatime/javatime_clock_hashcode.htm)此方法获取该时钟的哈希码。 |
| 5 | [`Instant instant()`](/javatime/javatime_clock_instant.htm)该方法获取时钟的当前时刻。 |
| 6 | [`long millis()`](/javatime/javatime_clock_millis.htm)此方法获取时钟的当前毫秒时刻。 |
| 7 | [`static Clock offset(Clock baseClock, Duration offsetDuration)`](/javatime/javatime_clock_offset.htm)此方法获取一个时钟，该时钟返回指定时钟的瞬间并添加指定的持续时间。 |
| 8 | [`static Clock system(ZoneId zone)`](/javatime/javatime_clock_system.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回当前时刻。 |
| 9 | [`static Clock systemDefaultZone()`](/javatime/javatime_clock_systemdefaultzone.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回当前时刻，并使用默认时区转换为日期和时间。 |
| 10 | [`static Clock systemUTC()`](/javatime/javatime_clock_systemutc.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回当前时刻，并使用 UTC 时区转换为日期和时间。 |
| 11 | [`static Clock tick(Clock baseClock, Duration tickDuration)`](/javatime/javatime_clock_tick.htm)此方法获取一个时钟，该时钟返回从指定时钟截断到指定持续时间最接近的出现时刻的时刻。 |
| 12 | [`static Clock tickMinutes(ZoneId zone)`](/javatime/javatime_clock_tickminutes.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回整分钟内的当前即时滴答声。 |
| 13 | [`static Clock tickSeconds(ZoneId zone)`](/javatime/javatime_clock_tickseconds.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟以整秒为单位返回当前即时滴答声。 |
| 14 | [`static Clock withZone(ZoneId zone)`](/javatime/javatime_clock_withzone.htm)此方法返回具有不同时区的该时钟的副本。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.lang.Object`