# Java.io.StringReader 类

## 介绍

`Java.io.StringReader`类是一个字符流，其源是字符串。

## 类声明

以下是`Java.io.StringReader`类的声明：

```
public class StringReader
   extends Reader
```

## 字段

以下是`Java.io.StringReader`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `StringReader(String)` 这将创建一个新的字符串读取器。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭流并释放与其关联的所有系统资源。 |
| 2 | `void mark(int readAheadLimit)` 此方法标记流中的当前位置。 |
| 3 | `boolean markSupported()` 此方法告知该流是否支持 `mark()` 操作，它确实支持。 |
| 4 | `int read()` 该方法读取单个字符。 |
| 5 | `int read(char[] cbuf, int off, int len)` 此方法将字符读入数组的一部分。 |
| 6 | `boolean ready()` 此方法告知该流是否已准备好读取。 |
| 7 | `void reset()` 此方法将流重置为最近的标记，或者重置为字符串的开头（如果从未标记过）。 |
| 8 | `long skip(long ns)` 此方法会跳过流中指定数量的字符。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Reader`
*   `Java.io.Object`