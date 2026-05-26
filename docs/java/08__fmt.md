# Java.io.CharArrayReader 类

## 介绍

`Java.io.CharArrayReader`类实现可用作字符输入流的字符缓冲区。

## 类声明

以下是`Java.io.CharArrayReader`类的声明：

```java
public class CharArrayReader
   extends Reader
```

## 字段

以下是`Java.io.CharArrayReader`类的字段：

*   `protected char[] buf` - 这是字符缓冲区。
*   `protected int count` - 这是该缓冲区末尾的索引。
*   `protected int MarkPos` - 这是缓冲区中标记的位置。
*   `protected int pos` - 这是当前缓冲区位置。
*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `CharArrayReader(char[] buf)` 这会根据指定的字符数组创建一个`CharArrayReader`。 |
| 2 | `CharArrayReader(char[] buf, int offset, int length)` 这会根据指定的字符数组创建一个`CharArrayReader`。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭流并释放与其关联的所有系统资源。 |
| 2 | `void mark(int readAheadLimit)` 此方法标记流中的当前位置。 |
| 3 | `boolean markSupported()` 此方法告知该流是否支持`mark()`操作，它确实支持。 |
| 4 | `int read()` 该方法读取单个字符。 |
| 5 | `int read(char[] b, int off, int len)` 此方法将字符读入数组的一部分。 |
| 6 | `boolean ready()` 此方法告知该流是否已准备好读取。 |
| 7 | `void reset()` 此方法将流重置为最近的标记，或者如果从未标记过则重置为开头。 |
| 8 | `long skip(long n)` 此方法会跳过字符。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Reader`
*   `Java.io.Object`