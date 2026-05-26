# Java.io.PipedWriter 类

## 介绍

`Java.io.PipedWriter`类是管道字符输出流。

## 类声明

以下是`Java.io.PipedWriter`类的声明：

```java
public class PipedWriter
   extends Writer
```

## 字段

以下是`Java.io.PipedWriter`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `PipedWriter()` 这将创建一个尚未连接到管道读取器的管道写入器。 |
| 2 | `PipedWriter(PipedReader snk)` 这将创建一个连接到指定管道读取器的管道写入器。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭此管道输出流并释放与此流关联的任何系统资源。 |
| 2 | `void connect(PipedReader snk)` 此方法将此管道写入器连接到接收器。 |
| 3 | `void flush()` 此方法刷新此输出流并强制写出任何缓冲的输出字符。 |
| 4 | `void write(char[] cbuf, int off, int len)` 此方法将指定字符数组中从偏移量 `off` 开始的 `len` 个字符写入此管道输出流。 |
| 5 | `void write(int c)` 此方法将指定的字符写入管道输出流。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Writer`
*   `Java.io.Object`