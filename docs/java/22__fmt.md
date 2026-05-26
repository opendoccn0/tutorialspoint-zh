# Java.io.FilterReader 类

## 介绍

`Java.io.FilterReader`类用于读取过滤后的字符流。以下是关于`FilterReader`的要点：

*   该类本身提供了将所有请求传递到所包含流的默认方法。
*   `FilterReader`的子类应该重写其中一些方法，并且还可以提供其他方法和字段。

## 类声明

以下是`Java.io.FilterReader`类的声明：

```
public abstract class FilterReader
   extends Reader
```

## 字段

以下是`Java.io.FilterReader`类的字段：

*   `protected Reader in` - 这是字符输入流。
*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| No. | 构造函数及描述 |
| :-- | :------------- |
| 1 | `protected FilterReader(Reader in)` 这将创建一个新的过滤阅读器。 |

## 类方法

| No. | 方法及说明 |
| :-- | :--------- |
| 1 | `void close()` 此方法关闭流并释放与其关联的所有系统资源。 |
| 2 | `void mark(int readAheadLimit)` 此方法标记流中的当前位置。 |
| 3 | `boolean markSupported()` 该方法告知该流是否支持`mark()`操作。 |
| 4 | `int read()` 该方法读取单个字符。 |
| 5 | `int read(char[] cbuf, int off, int len)` 此方法将字符读入数组的一部分。 |
| 6 | `boolean ready()` 此方法告知该流是否已准备好读取。 |
| 7 | `void reset()` 此方法重置流。 |
| 8 | `long skip(long n)` 此方法会跳过字符。 |

## 继承的方法

该类继承了以下类的方法：

*   `java.io.Reader`
*   `java.io.Object`