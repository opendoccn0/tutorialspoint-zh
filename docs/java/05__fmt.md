# Java.io.BufferedWriter 类

## 介绍

`Java.io.BufferedWriter`类将文本写入字符输出流，缓冲字符，以便提供单个字符、数组和字符串的高效写入。以下是有关`BufferedWriter`的要点：

*   可以指定缓冲区大小，也可以使用默认大小。
*   `Writer`立即将其输出发送到底层字符或字节流。

## 类声明

以下是`Java.io.BufferedWriter`类的声明：

```java
public class BufferedWriter extends Writer
```

## 字段

以下是`Java.io.BufferedWriter`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `BufferedWriter(Writer out)` 这将创建一个使用默认大小的输出缓冲区的缓冲字符输出流。 |
| 2 | `BufferedWriter(Writer out, int sz)` 这将创建一个新的缓冲字符输出流，该流使用给定大小的输出缓冲区。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭流，首先刷新它。 |
| 2 | `void flush()` 此方法刷新流。 |
| 3 | `void newLine()` 该方法写入一个行分隔符。 |
| 4 | `void write(char[] cbuf, int off, int len)` 此方法写入字符数组的一部分。 |
| 5 | `void write(int c)` 此方法写入单个字符。 |
| 6 | `void write(String s, int off, int len)` 此方法写入字符串的一部分。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Writer`
*   `Java.io.Object`