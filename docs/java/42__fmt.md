# Java.io.PushbackInputStream 类

## 介绍

`Java.io.PushbackInputStream`类向另一个输入流添加功能，即“推回”或“未读”一个字节的能力。

## 类声明

以下是`Java.io.PushbackInputStream`类的声明-

```
public class PushbackInputStream
   extends FilterInputStream
```

## 字段

以下是`Java.io.PushbackInputStream`类的字段-

*   `protected byte[] buf` - 这是推回缓冲区。
*   `protected int pos` - 这是推回缓冲区中将从中读取下一个字节的位置。
*   `protected InputStream in` - 这是要过滤的输入流。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `PushbackInputStream(InputStream in)` 这将创建一个 `PushbackInputStream` 并保存其参数（输入流）以供以后使用。 |
| 2 | `PushbackInputStream(InputStream in, int size)` 这将创建一个具有指定大小的推回缓冲区的 `PushbackInputStream`，并保存其参数（输入流）以供以后使用。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `int available()` 此方法返回可以从此输入流读取（或跳过）的字节数的估计值，而不会被该输入流的方法的下一次调用所阻塞。 |
| 2 | `void close()` 此方法关闭此输入流并释放与该流关联的所有系统资源。 |
| 3 | `void mark(int readlimit)` 此方法标记此输入流中的当前位置。 |
| 4 | `boolean markSupported()` 此方法测试此输入流是否支持标记和重置方法，但它不支持。 |
| 5 | `int read()` 此方法从此输入流中读取数据的下一个字节。 |
| 6 | `int read(byte[] b, int off, int len)` 此方法从此输入流中读取最多 `len` 个字节的数据到字节数组中。 |
| 7 | `void reset()` 此方法将此流重新定位到上次在此输入流上调用 `mark` 方法时的位置。 |
| 8 | `long skip(long n)` 此方法跳过并丢弃此输入流中的 `n` 个字节的数据。 |
| 9 | `void unread(byte[] b)` 此方法通过将字节数组复制到推回缓冲区的前面来推回字节数组。 |
| 10 | `void unread(byte[] b, int off, int len)` 此方法通过将字节数组的一部分复制到推回缓冲区的前面来推回字节数组的一部分。 |
| 11 | `void unread(int b)` 此方法通过将字节复制到推回缓冲区的前面来推回该字节。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.io.FilterInputStream`
*   `Java.io.Object`