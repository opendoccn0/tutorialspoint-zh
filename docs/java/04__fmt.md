# Java.io.BufferedReader 类

## 介绍

`Java.io.BufferedReader`类从字符输入流中读取文本，缓冲字符，以便提供字符、数组和行的高效读取。以下是有关 `BufferedReader` 的要点：

*   可以指定缓冲区大小，也可以使用默认大小。
*   `Reader` 发出的每个读取请求都会导致对底层字符或字节流发出相应的读取请求。

## 类声明

以下是`Java.io.BufferedReader`类的声明：

```
public class BufferedReader
   extends Reader
```

## 字段

以下是`Java.io.BufferedReader`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `BufferedReader(Reader in)` 这将创建一个使用默认大小的输入缓冲区的缓冲字符输入流。 |
| 2 | `BufferedReader(Reader in, int sz)` 这将创建一个使用指定大小的输入缓冲区的缓冲字符输入流。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭流并释放与其关联的所有系统资源。 |
| 2 | `void mark(int readAheadLimit)` 此方法标记流中的当前位置。 |
| 3 | `boolean markSupported()` 此方法告知该流是否支持 `mark()` 操作，它确实支持。 |
| 4 | `int read()` 该方法读取单个字符。 |
| 5 | `int read(char[] cbuf, int off, int len)` 此方法将字符读入数组的一部分。 |
| 6 | `String readLine()` 该方法读取一行文本。 |
| 7 | `boolean ready()` 此方法告知该流是否已准备好读取。 |
| 8 | `void reset()` 此方法重置流。 |
| 9 | `long skip(long n)` 此方法会跳过字符。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.io.Reader`
*   `java.io.Object`