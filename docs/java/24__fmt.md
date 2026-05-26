# Java.io.InputStream 类

## 介绍

`Java.io.InputStream`类是表示字节输入流的所有类的超类。需要定义`InputStream`子类的应用程序必须始终提供返回下一个输入字节的方法。

## 类声明

以下是`Java.io.InputStream`类的声明：

```
public abstract class InputStream
   extends Object
      implements Closeable
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `InputStream()` 单一构造函数 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `int available()` 此方法返回可以从此输入流读取（或跳过）的字节数的估计值，而不会被该输入流的方法的下一次调用所阻塞。 |
| 2 | `void close()` 此方法关闭此输入流并释放与该流关联的所有系统资源。 |
| 3 | `void mark(int readlimit)` 此方法标记此输入流中的当前位置。 |
| 4 | `boolean markSupported()` 此方法测试此输入流是否支持标记和重置方法。 |
| 5 | `abstract int read()` 该方法从输入流中读取下一个数据字节。 |
| 6 | `int read(byte[] b)` 该方法从输入流中读取一定数量的字节并将它们存储到缓冲区数组`b`中。 |
| 7 | `int read(byte[] b, int off, int len)` 此方法从输入流读取最多`len`个字节的数据到字节数组中。 |
| 8 | `void reset()` 此方法将此流重新定位到上次在此输入流上调用`mark`方法时的位置。 |
| 9 | `long skip(long n)` 此方法跳过并丢弃此输入流中的`n`个字节的数据。 |

## 继承的方法

该类继承了以下类的方法：

* `java.io.Object`