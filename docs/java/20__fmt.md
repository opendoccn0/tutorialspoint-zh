# Java.io.FilterInputStream 类

## 介绍

`Java.io.FilterInputStream`类包含一些其他输入流，它用作基本数据源，可能会沿途转换数据或提供附加功能。以下是关于`FilterInputStream`的要点：

*   该类本身只是使用将所有请求传递到所包含的输入流的版本来重写`InputStream`的所有方法。
*   该类的子类可以进一步重写其中一些方法，并且还可以提供附加的方法和字段。

## 类声明

以下是`Java.io.FilterInputStream`类的声明：

```java
public class FilterInputStream
   extends InputStream
```

## 字段

以下是`Java.io.FilterInputStream`类的字段：

*   `protected InputStream in` - 这是要过滤的输入流。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `protected FilterInputStream(InputStream in)` 这通过将参数分配给字段`this.in`来创建`FilterInputStream`以记住它以供以后使用。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `int available()` 此方法返回可以从此输入流读取（或跳过）的字节数的估计值，而不会被该输入流的方法的下一个调用者阻塞。 |
| 2 | `void close()` 此方法关闭此输入流并释放与该流关联的所有系统资源。 |
| 3 | `void mark(int readlimit)` 此方法标记此输入流中的当前位置。 |
| 4 | `boolean markSupported()` 此方法测试此输入流是否支持标记和重置方法。 |
| 5 | `int read()` 此方法从此输入流中读取数据的下一个字节。 |
| 6 | `int read(byte[] b)` 此方法从此输入流中读取最多`byte.length`字节的数据到字节数组中。 |
| 7 | `int read(byte[] b, int off, int len)` 此方法从此输入流中读取最多`len`个字节的数据到字节数组中。 |
| 8 | `void reset()` 此方法将此流重新定位到上次在此输入流上调用`mark`方法时的位置。 |
| 9 | `long skip(long n)` 此方法跳过并丢弃此输入流中的`n`个字节的数据。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.io.Object`