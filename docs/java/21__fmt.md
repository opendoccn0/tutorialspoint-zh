# Java.io.FilterOutputStream 类

## 介绍

`Java.io.FilterOutputStream`类是所有过滤输出流的类的超类。以下是关于`FilterOutputStream`的要点：

- 该类本身只是使用将所有请求传递到所包含的输出流的版本来重写`OutputStream`的所有方法。
- 该类的子类可以进一步重写其中一些方法，并且还可以提供附加的方法和字段。

## 类声明

以下是`Java.io.FilterOutputStream`类的声明：

```
public class FilterOutputStream
   extends OutputStream
```

## 字段

以下是`Java.io.FilterOutputStream`类的字段：

- `protected OutputStream out` - 这是要过滤的输出流。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `FilterOutputStream(OutputStream out)` 这将创建一个构建在指定的底层输出流之上的输出流过滤器。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭此输出流并释放与该流关联的所有系统资源。 |
| 2 | `void flush()` 此方法刷新此输出流并强制将任何缓冲的输出字节写出到流中。 |
| 3 | `void write(byte[] b)` 此方法将`b.length`字节写入此输出流。 |
| 4 | `void write(byte[] b, int off, int len)` 此方法将从偏移量`off`开始的指定字节数组中的`len`个字节写入此输出流。 |
| 5 | `void write(int b)` 此方法将指定的字节写入此输出流。 |

## 继承的方法

该类继承了以下类的方法：

- `Java.io.Object`