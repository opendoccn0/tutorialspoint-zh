# Java.io.PushbackReader 类

## 介绍

`Java.io.PushbackReader`类是一个字符流读取器，允许将字符推回到流中。

## 类声明

`以下是Java.io.PushbackReader`类的声明-

```
public class PushbackReader
   extends FilterReader
```

## 字段

`以下是Java.io.PushbackReader`类的字段-

*   `protected Reader in` - 这是字符输入流。
*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `PushbackReader(Reader in)` 这将创建一个带有单字符推回缓冲区的新推回读取器。 |
| 2 | `PushbackReader(Reader in, int size)` 这将创建一个具有给定大小的推回缓冲区的新推回读取器。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭流并释放与其关联的所有系统资源。 |
| 2 | `void mark(int readAheadLimit)` 此方法标记流中的当前位置。 |
| 3 | `boolean markSupported()` 此方法告知此流是否支持 `mark()` 操作，但它不支持。 |
| 4 | `int read()` 该方法读取单个字符。 |
| 5 | `int read(char[] cbuf, int off, int len)` 此方法将字符读入数组的一部分。 |
| 6 | `boolean ready()` 此方法告知该流是否已准备好读取。 |
| 7 | `void reset()` 此方法重置流。 |
| 8 | `long skip(long n)` 此方法会跳过字符。 |
| 9 | `void unread(char[] cbuf)` 此方法通过将字符数组复制到推回缓冲区的前面来推回字符数组。 |
| 10 | `void unread(char[] cbuf, int off, int len)` 此方法通过将字符数组的一部分复制到推回缓冲区的前面来推回该部分。 |
| 11 | `void unread(int c)` 此方法通过将单个字符复制到推回缓冲区的前面来推回单个字符。 |

## 继承的方法

该类继承了以下类的方法 -

*   `Java.io.Reader`
*   `Java.io.Object`