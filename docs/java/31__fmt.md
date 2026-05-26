# Java.io.ObjectOutputStream.PutField 类

## 介绍

`Java.io.ObjectOutputStream.PutField`类提供对要写入`ObjectOutput`的持久字段的编程访问。

## 类声明

以下是`Java.io.ObjectOutputStream.PutField`类的声明：

```java
public abstract static class ObjectOutputStream.PutField
   extends Object
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `ObjectOutputStream.PutField()` 单一构造函数 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `abstract void put(String name, boolean val)` 此方法将指定布尔字段的值放入持久字段中。 |
| 2 | `abstract void put(String name, byte val)` 此方法将指定字节字段的值放入持久字段中。 |
| 3 | `abstract void put(String name, char val)` 此方法将指定的`char`字段的值放入持久字段中。 |
| 4 | `abstract void put(String name, double val)` 此方法将命名双字段的值放入持久字段中。 |
| 5 | `abstract void put(String name, float val)` 此方法将命名浮点字段的值放入持久字段中。 |
| 6 | `abstract void put(String name, int val)` 此方法将指定`int`字段的值放入持久字段中。 |
| 7 | `abstract void put(String name, long val)` 此方法将命名长字段的值放入持久字段中。 |
| 8 | `abstract void put(String name, Object val)` 此方法将指定对象字段的值放入持久字段中。 |
| 9 | `abstract void put(String name, short val)` 此方法将命名短字段的值放入持久字段中。 |

## 继承的方法

该类继承了以下类的方法：

* `java.lang.Object`