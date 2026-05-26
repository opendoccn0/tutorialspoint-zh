# Java.io.FileDescriptor 类

## 介绍

`Java.io.FileDescriptor`类实例充当底层特定于机器的结构的不透明句柄，表示打开的文件、打开的套接字或其他字节源或接收器。以下是有关`FileDescriptor`的要点：

*   文件描述符的主要实际用途是创建`FileInputStream`或`FileOutputStream`来包含它。
*   应用程序不应创建自己的文件描述符。

## 类声明

以下是`Java.io.FileDescriptor`类的声明：

```
public final class FileDescriptor
   extends Object
```

## 字段

以下是`Java.io.FileDescriptor`类的字段：

*   `static FileDescriptor err` - 这是标准错误流的句柄。
*   `static FileDescriptor in` - 这是标准输入流的句柄。
*   `static FileDescriptor out` - 这是标准输出流的句柄。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `FileDescriptor()` 此方法构造一个（无效的）`FileDescriptor`对象。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void sync()` 此方法强制所有系统缓冲区与底层设备同步。 |
| 2 | `boolean valid()` 此方法测试此文件描述符对象是否有效。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Object`