# Java.io.StringBufferInputStream 类

## 介绍

Java.io.StringBufferInputStream类允许应用程序创建输入流，其中读取的字节由字符串的内容提供。应用程序还可以使用`ByteArrayInputStream`从字节数组中读取字节。此类仅使用字符串中每个字符的低八位。

Oracle 已弃用此类，不应再使用。

## 类声明

以下是`Java.io.StringBufferInputStream`类的声明：

```
public class StringBufferInputStream
   extends InputStream
```

## 字段

以下是`Java.io.StringBufferInputStream`类的字段：

*   `protected String buffer` - 这是从中读取字节的字符串。
*   `protected int count` - 这是输入流缓冲区中的有效字符数。
*   `protected int pos` - 这是从输入流缓冲区读取的下一个字符的索引。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `StringBufferInputStream(String s)` 这将创建一个字符串输入流以从指定字符串读取数据。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `int available()` 此方法返回可以在不阻塞的情况下从输入流读取的字节数。 |
| 2 | `int read()` 此方法从此输入流中读取数据的下一个字节。 |
| 3 | `int read(byte[] b, int off, int len)` 此方法从此输入流中读取最多 len 个字节的数据到字节数组中。 |
| 4 | `void reset()` 此方法重置输入流以开始从此输入流的基础缓冲区的第一个字符读取。 |
| 5 | `long skip(long n)` 此方法会跳过此输入流中的 n 个字节的输入。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.InputStream`
*   `Java.io.Object`