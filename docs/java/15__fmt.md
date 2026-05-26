# Java.io.FileInputStream 类

## 介绍

`Java.io.FileInputStream`类从文件系统中的文件获取输入字节。哪些文件可用取决于主机环境。主要用途包括：

*   此类用于读取原始字节流，例如图像数据。
*   要读取字符流，请使用`FileReader`。

## 类声明

`Java.io.FileInputStream`类的声明如下：

```java
public class FileInputStream
   extends InputStream
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | **FileInputStream(File file)** <br> 通过打开与实际文件（由文件系统中的`File`对象`file`命名）的连接来创建`FileInputStream`。 |
| 2 | **FileInputStream(FileDescriptor fdObj)** <br> 通过使用文件描述符`fdObj`创建一个`FileInputStream`，它表示与文件系统中实际文件的现有连接。 |
| 3 | **FileInputStream(String name)** <br> 通过打开到实际文件的连接来创建`FileInputStream`，该文件由文件系统中的路径名`name`命名。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `int available()` <br> 返回可从此输入流读取（或跳过）的剩余字节数的估计值，而不会被该输入流的下一个方法调用所阻塞。 |
| 2 | `void close()` <br> 关闭此文件输入流并释放与该流关联的所有系统资源。 |
| 3 | `protected void finalize()` <br> 确保在不再引用该文件输入流时调用该文件输入流的`close`方法。 |
| 4 | `FileChannel getChannel()` <br> 返回与此文件输入流关联的唯一`FileChannel`对象。 |
| 5 | `FileDescriptor getFD()` <br> 返回`FileDescriptor`对象，该对象表示与此`FileInputStream`使用的文件系统中的实际文件的连接。 |
| 6 | `int read()` <br> 从此输入流中读取一个字节的数据。 |
| 7 | `int read(byte[] b)` <br> 从此输入流中读取最多`b.length`个字节的数据到字节数组中。 |
| 8 | `int read(byte[] b, int off, int len)` <br> 从此输入流中读取最多`len`个字节的数据到字节数组中。 |
| 9 | `long skip(long n)` <br> 跳过并丢弃输入流中的`n`个字节的数据。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.io.InputStream`
*   `java.io.Object`