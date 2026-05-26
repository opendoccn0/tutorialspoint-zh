# Java.io.FilterWriter 类

## 介绍

Java.io.FilterWriter类用于编写过滤的字符流。以下是关于 FilterWriter 的要点 -

*   该类本身提供了将所有请求传递到所包含流的默认方法。
*   FilterWriter 的子类应该重写其中一些方法，并且还可以提供其他方法和字段。

## 类声明

以下是`Java.io.FilterWriter`类的声明-

```
public abstract class FilterWriter
   extends Writer
```

## 字段

以下是`Java.io.FilterWriter`类的字段-

*   `protected Writer in` - 这是字符输出流。
*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 先生。 | 构造函数及描述 |
| :--- | :--- |
| 1 | `protected FilterWriter（写入器）`这将创建一个新的过滤写入器。 |

## 类方法

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法刷新流。 |
| 2 | `void flush()` 此方法刷新流。 |
| 3 | `void write(char[] cbuf, int off, int len)` 此方法写入字符数组的一部分。 |
| 4 | `void write(int c)` 此方法写入单个字符。 |
| 5 | `void write(String str, int off, int len)` 此方法写入字符串的一部分。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.io.Writer`
*   `Java.io.Object`