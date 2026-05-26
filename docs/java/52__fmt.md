# Java.io.Writer类

## 介绍

`Java.io.Writer`类是用于写入字符流的抽象类。

## 类声明

`以下是Java.io.Writer`类的声明-

```
public abstract class Writer
   extends Object
      implements Appendable, Closeable, Flushable
```

## 字段

`以下是Java.io.Writer`类的字段-

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `protected Writer()` 这将创建一个新的字符流编写器，其关键部分将在编写器本身上同步。 |
| 2 | `protected Writer(Object lock)` 这将创建一个新的字符流编写器，其关键部分将在给定对象上同步。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `append(char c)` 此方法将指定的字符附加到该编写器。 |
| 2 | `append(CharSequence csq)` 此方法将指定的字符序列附加到此编写器。 |
| 3 | `append(CharSequence csq, int start, int end)` 此方法将指定字符序列的子序列附加到此编写器。 |
| 4 | `close()` 此方法会丢失流，首先刷新它。 |
| 5 | `flush()` 此方法刷新流。 |
| 6 | `write(char[] cbuf)` 该方法写入一个字符数组。 |
| 7 | `write(char[] cbuf, int off, int len)` 此方法写入字符数组的一部分。 |
| 8 | `write(int c)` 此方法写入单个字符。 |
| 9 | `write(String str)` 该方法写入一个字符串。 |
| 10 | `write(String str, int off, int len)` 此方法写入字符串的一部分。 |

## 继承的方法

该类继承了以下类的方法 -

*   `java.io.Object`