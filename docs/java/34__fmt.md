# Java.io.OutputStream 类

## 介绍

`Java.io.OutputStream`类是表示字节输出流的所有类的超类。输出流接受输出字节并将它们发送到某个接收器。需要定义`OutputStream`子类的应用程序必须始终提供至少一种写入一个字节输出的方法。

## 类声明

以下是`Java.io.OutputStream`类的声明-

```
public abstract class OutputStream
   extends Object
      implements Closeable, Flushable
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `OutputStream()` 单一构造函数。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭此输出流并释放与此流关联的所有系统资源。 |
| 2 | `void flush()` 此方法刷新此输出流并强制写出任何缓冲的输出字节。 |
| 3 | `void write(byte[] b)` 此方法将指定字节数组中的`b.length`字节写入此输出流。 |
| 4 | `void write(byte[] b, int off, int len)` 此方法将从偏移量`off`开始的指定字节数组中的`len`个字节写入此输出流。 |
| 5 | `abstract void write(int b)` 此方法将指定的字节写入此输出流。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.io.Object`