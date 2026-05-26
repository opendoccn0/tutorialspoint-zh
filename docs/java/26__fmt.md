# Java.io.LineNumberInputStream 类

## 介绍

`Java.io.LineNumberInputStream`类是一个输入流过滤器，它提供跟踪当前行号的附加功能。行是以回车符 (`'\r'`)、换行符 (`'\n'`) 或回车符后紧跟换行符结尾的字节序列。

## 类声明

以下是`Java.io.LineNumberInputStream`类的声明：

```java
public class LineNumberInputStream
   extends Reader
```

## 字段

以下是`Java.io.LineNumberInputStream`类的字段：

*   `protected InputStream in` - 这是要过滤的输入流。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `LineNumberInputStream(InputStream in)` 这将构造一个换行数字输入流，该流从指定的输入流中读取其输入。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `int available()` 此方法返回可以从此输入流中无阻塞读取的字节数。 |
| 2 | `int getLineNumber()` 该方法返回当前行号。 |
| 3 | `void mark(int readlimit)` 此方法标记此输入流中的当前位置。 |
| 4 | `int read()` 此方法从此输入流中读取数据的下一个字节。 |
| 5 | `int read(byte[] b, int off, int len)` 此方法从此输入流中读取最多 `len` 个字节的数据到字节数组中。 |
| 6 | `void reset()` 此方法将此流重新定位到上次在此输入流上调用 `mark` 方法时的位置。 |
| 7 | `void setLineNumber(int lineNumber)` 此方法将行号设置为指定的参数。 |
| 8 | `long skip(long n)` 此方法跳过并丢弃此输入流中的 `n` 个字节的数据。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.FilterInputStream`
*   `Java.io.Object`