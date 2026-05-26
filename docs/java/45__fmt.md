# Java.io.Reader类

## 介绍

`Java.io.Reader`类是一个用于读取字符流的抽象类。

## 类声明

以下是`Java.io.Reader`类的声明：

```
public class Reader
   extends Object
      implements DataOutput, DataInput, Closeable
```

## 字段

以下是`Java.io.Reader`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `protected Reader()` 这将创建一个新的字符流读取器，其关键部分将在读取器本身上同步。 |
| 2 | `protected Reader(Object lock)` 这将创建一个新的字符流读取器，其关键部分将在给定对象上同步。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `abstract void close()` 此方法关闭流并释放与其关联的所有系统资源。 |
| 2 | `void mark(int readAheadLimit)` 此方法标记流中的当前位置。 |
| 3 | `boolean markSupported()` 该方法告知该流是否支持`mark()`操作。 |
| 4 | `int read()` 该方法读取单个字符。 |
| 5 | `int read(char[] cbuf)` 该方法将字符读入数组。 |
| 6 | `abstract int read(char[] cbuf, int off, int len)` 此方法将字符读入数组的一部分。 |
| 7 | `int read(CharBuffer target)` 此方法尝试将字符读入指定的字符缓冲区。 |
| 8 | `boolean ready()` 此方法告知该流是否已准备好读取。 |
| 9 | `void reset()` 此方法重置流。 |
| 10 | `long skip(long n)` 此方法会跳过字符。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Object`