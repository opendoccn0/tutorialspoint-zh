# Java.io.ObjectInputStream.GetField 类

## 介绍

`Java.io.ObjectInputStream.GetField`类提供对从输入流读取的持久字段的访问。

## 类声明

以下是`Java.io.ObjectInputStream.GetField`类的声明：

```java
public abstract static class ObjectInputStream.GetField
   extends Object
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `ObjectInputStream.GetField()` 单一构造函数 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`defaulted(String name)`](/java/io/objectinputstream.getfield_defaulted.htm) 如果指定字段是默认字段并且在此流中没有值，则此方法返回 true。 |
| 2 | [`get(String name, boolean val)`](/java/io/objectinputstream.getfield_get_boolean.htm) 此方法从持久字段中获取指定布尔字段的值。 |
| 3 | [`get(String name, byte val)`](/java/io/objectinputstream.getfield_get_byte.htm) 此方法从持久字段中获取指定字节字段的值。 |
| 4 | [`get(String name, char val)`](/java/io/objectinputstream.getfield_get_char.htm) 此方法从持久字段中获取指定 char 字段的值。 |
| 5 | [`get(String name, double val)`](/java/io/objectinputstream.getfield_get_double.htm) 此方法从持久字段中获取命名双字段的值。 |
| 6 | [`get(String name, float val)`](/java/io/objectinputstream.getfield_get_float.htm) 此方法从持久字段中获取指定浮点字段的值。 |
| 7 | [`get(String name, int val)`](/java/io/objectinputstream.getfield_get_int.htm) 此方法从持久字段中获取指定 int 字段的值。 |
| 8 | [`get(String name, long val)`](/java/io/objectinputstream.getfield_get_long.htm) 此方法从持久字段中获取指定长字段的值。 |
| 9 | [`get(String name, Object val)`](/java/io/objectinputstream.getfield_get_object.htm) 此方法从持久字段中获取指定对象字段的值。 |
| 10 | [`get(String name, short val)`](/java/io/objectinputstream.getfield_get_short.htm) 此方法从持久字段中获取指定短字段的值。 |
| 11 | [`getObjectStreamClass()`](/java/io/objectinputstream.getfield_getobjectstreamclass.htm) 此方法获取描述流中字段的`ObjectStreamClass`。 |

## 继承的方法

该类继承了以下类的方法：

* `Java.io.Object`