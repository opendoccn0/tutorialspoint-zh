# `Java.io.StringWriter` 类

## 介绍

`Java.io.StringWriter`类是一个字符流，它将其输出收集在字符串缓冲区中，然后可用于构造字符串。关闭 `StringWriter` 没有任何效果。可以在流关闭后调用此类中的方法，而不会生成 `IOException`。

## 类声明

以下是`Java.io.StringWriter`类的声明-

```
public class StringWriter
  extends Writer
```

## 场地

以下是`Java.io.StringWriter`类的字段-

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 先生。 | 构造函数及描述 |
| --- | --- |
| 1 | `StringWriter()` 这将使用默认的初始字符串缓冲区大小创建一个新的字符串编写器。 |
| 2 | `StringWriter(int 初始大小)` 这将使用指定的初始字符串缓冲区大小创建一个新的字符串编写器。 |

## 类方法

| 先生。 | 方法及说明 |
| --- | --- |
| 1 | [`StringWriter append(char c)`](/java/io/stringwriter_append.htm) 此方法将指定的字符附加到该编写器。 |
| 2 | [`StringWriter append(CharSequence csq)`](/java/io/stringwriter_append_sequence.htm) 此方法将指定的字符序列附加到此编写器。 |
| 3 | [`StringWriter append(CharSequence csq, int 开始, int 结束)`](/java/io/stringwriter_append_subsequence.htm) 此方法将指定字符序列的子序列附加到此编写器。 |
| 4 | [`void close()`](/java/io/stringwriter_close.htm) 关闭 `StringWriter` 没有任何效果。 |
| 5 | [`void flush()`](/java/io/stringwriter_flush.htm) 此方法刷新流。 |
| 6 | [`StringBuffer getBuffer()`](/java/io/stringwriter_getbuffer.htm) 该方法返回字符串缓冲区本身。 |
| 7 | [`String toString()`](/java/io/stringwriter_tostring.htm) 此方法以字符串形式返回缓冲区的当前值。 |
| 8 | [`void write(char[] cbuf, int off, int len)`](/java/io/stringwriter_write_char.htm) 此方法写入字符数组的一部分。 |
| 9 | [`void write(int c)`](/java/io/stringwriter_write.htm) 此方法写入单个字符。 |
| 10 | [`void write(String str)`](/java/io/stringwriter_write_string.htm) 该方法写入一个字符串。 |
| 11 | [`void write(String str, int 关闭, int len)`](/java/io/stringwriter_write_string_len.htm) 此方法写入字符串的一部分。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.io.Writer`
*   `Java.io.Object`