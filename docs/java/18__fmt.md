# Java.io.FileReader 类

## 介绍

Java.io.FileReader类是读取字符文件的便利类。以下是有关`FileReader`的要点 -

*   此类的构造函数假定默认字符编码和默认字节缓冲区大小是适当的。
*   `FileReader`用于读取字符流。要读取原始字节流，请使用`FileInputStream`。

## 类声明

以下是`Java.io.FileReader`类的声明-

```
public class FileReader
   extends InputStreamReader
```

## 场地

以下是`Java.io.FileReader`类的字段-

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 先生。 | 构造函数及描述 |
| :--- | :--- |
| 1 | `FileReader(File file)`给定要读取的文件，这将创建一个新的`FileReader`。 |
| 2 | `FileReader(FileDescriptor fd)`这将创建一个新的`FileReader`，并提供要读取的`FileDescriptor`。 |
| 3 | `FileReader(String fileName)`这将创建一个新的`FileReader`，并给出要读取的文件的名称。 |

## 类方法

该类继承了以下类的方法 -

*   `Java.io.InputStreamReader`
*   `java.util.Reader`
*   `Java.io.Object`