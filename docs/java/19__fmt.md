# Java.io.FileWriter 类

## 介绍

`Java.io.FileWriter`类是用于编写字符文件的便利类。以下是有关`FileWriter`的要点 -

*   此类的构造函数假定默认字符编码和默认字节缓冲区大小是可接受的。
*   `FileWriter`用于写入字符流。要写入原始字节流，请使用`FileOutputStream`。

## 类声明

以下是`Java.io.FileWriter`类的声明：

```
public class FileWriter
   extends OutputStreamWriter
```

## 字段

以下是`Java.io.FileWriter`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `FileWriter(File file)` 给定`File`对象，这将构造一个`FileWriter`对象。 |
| 2 | `FileWriter(File file, boolean append)` 给定`File`对象，这将构造一个`FileWriter`对象。 |
| 3 | `FileWriter(FileDescriptor fd)` 这将构造一个与文件描述符关联的`FileWriter`对象。 |
| 4 | `FileWriter(String fileName)` 这将构造一个给定文件名的`FileWriter`对象。 |
| 5 | `FileWriter(String fileName, boolean append)` 这将构造一个`FileWriter`对象，给定一个文件名和一个布尔值，指示是否追加写入的数据。 |

## 类方法

该类继承了以下类的方法：

*   `java.io.OutputStreamWriter`
*   `java.io.Writer`
*   `java.io.Object`