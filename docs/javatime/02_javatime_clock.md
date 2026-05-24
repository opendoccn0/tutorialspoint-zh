# java.time.Clock 类

* * *

## 介绍

java.time.Clock类使用时区提供对当前时刻、日期和时间的访问**。**

## 类声明

**以下是java.io.Clock**类的声明-

```
public abstract class Clock
   extends Object

```

## 类构造函数

| 先生。 | 构造函数及描述 |
| 1 | **受保护的时钟()**这将创建一个时钟。 |

## 类方法

| 先生。 | 方法及说明 |
| 1 | [布尔等于（对象 obj）](/javatime/javatime_clock_equals.htm)此方法检查该时钟是否等于另一个时钟。 |
| 2 | [静态时钟固定（即时固定Instant，ZoneId区域）](/javatime/javatime_clock_fixed.htm)此方法获得始终返回同一时刻的时钟。 |
| 3 | [抽象 ZoneId getZone()](/javatime/javatime_clock_getzone.htm)此方法获取用于创建日期和时间的时区。 |
| 4 | [int 哈希码()](/javatime/javatime_clock_hashcode.htm)此方法获取该时钟的哈希码。 |
| 5 | [int 即时()](/javatime/javatime_clock_instant.htm)该方法获取时钟的当前时刻。 |
| 6 | [长毫秒()](/javatime/javatime_clock_millis.htm)此方法获取时钟的当前毫秒时刻。 |
| 7 | [静态时钟偏移（时钟baseClock，持续时间offsetDuration）](/javatime/javatime_clock_offset.htm)此方法获取一个时钟，该时钟返回指定时钟的瞬间并添加指定的持续时间。 |
| 8 | [静态时钟系统（ZoneId区域）](/javatime/javatime_clock_system.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回当前时刻。 |
| 9 | [静态时钟系统DefaultZone()](/javatime/javatime_clock_systemdefaultzone.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回当前时刻，并使用默认时区转换为日期和时间。 |
| 10 | [静态时钟系统UTC()](/javatime/javatime_clock_systemutc.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回当前时刻，并使用 UTC 时区转换为日期和时间。 |
| 11 | [静态时钟滴答（时钟基准时钟，持续时间滴答持续时间）](/javatime/javatime_clock_tick.htm)此方法获取一个时钟，该时钟返回从指定时钟截断到指定持续时间最接近的出现时刻的时刻。 |
| 12 | [静态时钟刻度分钟（ZoneId 区域）](/javatime/javatime_clock_tickminutes.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟返回整分钟内的当前即时滴答声。 |
| 13 | [静态时钟tickSeconds（ZoneId区域）](/javatime/javatime_clock_tickseconds.htm)此方法获取一个时钟，该时钟使用最佳可用系统时钟以整秒为单位返回当前即时滴答声。 |
| 14 | [静态时钟 withZone(ZoneId zone)](/javatime/javatime_clock_withzone.htm)此方法返回具有不同时区的该时钟的副本。 |

## 继承的方法

该类继承了以下类的方法 -

*   Java.lang.Object