# Java.io.CharArrayWriter 类

## 介绍

`Java.io.CharArrayWriter`类实现了**一个**可用作`Writer`的字符缓冲区。当数据写入流时，缓冲区会自动增长。

## 类声明

以下是`Java.io.CharArrayWriter`类的声明：

```java
public class CharArrayWriter
   extends Writer
```

## 字段

以下是`Java.io.CharArrayWriter`类的字段：

*   `protected char[] buf` - 这是存储数据的缓冲区。
*   `protected int count` - 这是缓冲区中的字符数。
*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `CharArrayWriter()` 这会根据指定的字符数组创建一个`CharArrayReader`。 |
| 2 | `CharArrayWriter(int 初始大小)` 这将创建一个具有指定初始大小的新`CharArrayWriter`。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`CharArrayWriter append(char c)`](/java/io/chararraywriter_append.htm) 此方法将指定的字符附加到该编写器。 |
| 2 | [`CharArrayWriter append(CharSequence csq)`](/java/io/chararraywriter_append_char.htm) 此方法将指定的字符序列附加到此编写器。 |
| 3 | [`CharArrayWriter append(CharSequence csq, int start, int end)`](/java/io/chararraywriter_append_subsequence.htm) 此方法将指定字符序列的子序列附加到此编写器。 |
| 4 | [`void close()`](/java/io/chararraywriter_close.htm) 该方法关闭流。 |
| 5 | [`void flush()`](/java/io/chararraywriter_flush.htm) 此方法刷新流。 |
| 6 | [`void reset()`](/java/io/chararraywriter_reset.htm) 此方法会重置缓冲区，以便您可以再次使用它，而无需丢弃已经分配的缓冲区。 |
| 7 | `int size()` 该方法返回缓冲区的当前大小。 |
| 8 | [`char[] toCharArray()`](/java/io/chararraywriter_tochararray.htm) 此方法返回输入数据的副本。 |
| 9 | [`String toString()`](/java/io/chararraywriter_tostring.htm) 此方法将输入数据转换为字符串。 |
| 10 | [`void write(char[] c, int off, int len)`](/java/io/chararraywriter_write_char_len.htm) 该方法将字符写入缓冲区。 |
| 11 | [`void write(int c)`](/java/io/chararraywriter_write_char.htm) 该方法将一个字符写入缓冲区。 |
| 12 | [`void write(String str, int off, int len)`](/java/io/chararraywriter_write_string.htm) 此方法将字符串的一部分写入缓冲区。 |
| 13 | [`void writeTo(Writer out)`](/java/io/chararraywriter_writeto.htm) 该方法将缓冲区的内容写入另一个字符流。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Writer`
*   `Java.io.Object`