# Java.io.BufferedInputStream 类

## 介绍

`Java.io.BufferedInputStream`类向另一个输入流添加了功能，即缓冲输入并支持标记和重置方法的能力。以下是有关`BufferedInputStream`的要点 -

*   创建`BufferedInputStream`时，会创建一个内部缓冲区数组。
*   当读取或跳过流中的字节时，内部缓冲区会根据需要从包含的输入流中重新填充，一次填充多个字节。

## 类声明

以下是`Java.io.BufferedInputStream`类的声明-

```java
public class BufferedInputStream
   extends FilterInputStream
```

## 场地

以下是`Java.io.BufferedInputStream`类的字段-

*   `protected byte[] buf` - 这是存储数据的内部缓冲区数组。
*   `protected int count` - 这是比缓冲区中最后一个有效字节的索引大一的索引。
*   `protected int marklimit` - 这是调用`mark`方法后在后续调用`reset`方法失败之前允许的最大预读。
*   `protected int markpos` - 这是调用最后一个标记方法时`pos`字段的值。
*   `protected int pos` - 这是缓冲区中的当前位置。
*   `protected InputStream in` - 这是要过滤的输入流。

## 类构造函数

| 先生。 | 构造函数及描述 |
| :--- | :--- |
| 1 | `BufferedInputStream(InputStream in)` 这将创建一个`BufferedInputStream`并保存其参数（输入流）以供以后使用。 |
| 2 | `BufferedInputStream(InputStream in, int size)` 这将创建一个具有指定缓冲区大小的`BufferedInputStream`，并保存其参数（输入流）以供以后使用。 |

## 类方法

| 先生。 | 方法及说明 |
| :--- | :--- |
| 1 | `int available()` 此方法返回可以从此输入流读取（或跳过）的字节数的估计值，而不会被该输入流的方法的下一次调用所阻塞。 |
| 2 | `void close()` 此方法关闭此输入流并释放与该流关联的所有系统资源。 |
| 3 | `void mark(int readlimit)` 该方法见`InputStream`的`mark`方法的通用约定。 |
| 4 | `boolean markSupported()` 此方法测试此输入流是否支持标记和重置方法。 |
| 5 | `int read()` 该方法从输入流中读取下一个数据字节。 |
| 6 | `int read(byte[] b, int off, int len)` 此方法从给定的偏移量开始将此字节输入流中的字节读取到指定的字节数组中。 |
| 7 | `void reset()` 此方法将此流重新定位到上次在此输入流上调用`mark`方法时的位置。 |
| 8 | `long skip(long n)` 此方法跳过并丢弃此输入流中的`n`个字节的数据。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.io.FilterInputStream`
*   `Java.io.Object`