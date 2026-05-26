# Java.io.PipedOutputStream 类

## 介绍

`Java.io.PipedOutputStream`类是一个管道输出流，可以连接到管道输入流以创建通信管道。以下是有关`PipedOutputStream`的要点：

- 管道输出流是管道的发送端。
- 不建议尝试在单个线程中使用这两个对象，因为这可能会导致线程死锁。
- 数据由一个线程写入`PipedOutputStream`对象，而数据由另一线程从连接的`PipedInputStream`读取。
- 如果从连接的管道输入流读取数据字节的线程不再活动，则称管道已损坏。

## 类声明

以下是`Java.io.PipedOutputStream`类的声明：

```
public class PipedOutputStream
   extends OutputStream
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `PipedOutputStream()` 这将创建一个尚未连接到管道输入流的管道输出流。 |
| 2 | `PipedOutputStream(PipedInputStream snk)` 这将创建连接到指定管道输入流的管道输出流。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭此管道输出流并释放与此流关联的任何系统资源。 |
| 2 | `void connect(PipedInputStream snk)` 此方法将此管道输出流连接到接收器。 |
| 3 | `void flush()` 此方法刷新此输出流并强制写出任何缓冲的输出字节。 |
| 4 | `void write(byte[] b, int off, int len)` 此方法将从偏移量`off`开始的指定字节数组中的`len`个字节写入此管道输出流。 |
| 5 | `void write(int b)` 此方法将指定的字节写入管道输出流。 |

## 继承的方法

该类继承了以下类的方法：

- `Java.io.OutputStream`
- `Java.io.Object`