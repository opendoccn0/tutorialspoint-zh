# Java.io.FileOutputStream 类

## 介绍

`Java.io.FileOutputStream`类是用于将数据写入`File`或`FileDescriptor`的输出流。以下是有关`FileOutputStream`的要点：

- 此类用于写入原始字节流，例如图像数据。
- 要写入字符流，请使用`FileWriter`。

## 类声明

以下是`Java.io.FileOutputStream`类的声明：

```
public class FileOutputStream
   extends OutputStream
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | **`FileOutputStream(File file)`** <br> 这将创建一个文件输出流以写入由指定`File`对象表示的文件。 |
| 2 | **`FileOutputStream(File file, boolean append)`** <br> 这将创建一个文件输出流以写入由指定`File`对象表示的文件。 |
| 3 | **`FileOutputStream(FileDescriptor fdObj)`** <br> 这将创建一个输出文件流以写入指定的文件描述符，该文件描述符表示与文件系统中实际文件的现有连接。 |
| 4 | **`FileOutputStream(String name)`** <br> 这将创建一个输出文件流以写入具有指定名称的文件。 |
| 5 | **`FileOutputStream(String name, boolean append)`** <br> 这将创建一个输出文件流以写入具有指定名称的文件。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | **`void close()`** <br> 此方法关闭此文件输出流并释放与此流关联的任何系统资源。 |
| 2 | **`protected void finalize()`** <br> 该方法清理与文件的连接，并确保当不再有对此流的引用时调用该文件输出流的`close`方法。 |
| 3 | **`FileChannel getChannel()`** <br> 此方法返回与此文件输出流关联的唯一`FileChannel`对象。 |
| 4 | **`FileDescriptor getFD()`** <br> 此方法返回与该流关联的文件描述符。 |
| 5 | **`void write(byte[] b)`** <br> 此方法将指定字节数组中的`b.length`字节写入此文件输出流。 |
| 6 | **`void write(byte[] b, int off, int len)`** <br> 此方法将从偏移量`off`开始的指定字节数组中的`len`个字节写入此文件输出流。 |
| 7 | **`void write(int b)`** <br> 此方法将指定字节写入此文件输出流。 |

## 继承的方法

该类继承了以下类的方法：

- `Java.io.OutputStream`
- `Java.io.Object`