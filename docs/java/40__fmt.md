# Java.io.PrintStream 类

## 介绍

`Java.io.PrintStream`类向另一个输出流添加了功能，即能够方便地打印各种数据值的表示形式。

## 类声明

以下是`Java.io.PrintStream`类的声明：

```java
public class PrintStream
   extends FilterOutputStream
      implements Appendable, Closeable
```

## 字段

以下是`Java.io.PrintStream`类的字段：

*   `protected OutputStream out` - 这是要过滤的输出流。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `PrintStream(File file)` 这将使用指定的文件创建一个新的打印流，无需自动行刷新。 |
| 2 | `PrintStream(File file, String csn)` 这将创建一个具有指定文件和字符集的新打印流，无需自动行刷新。 |
| 3 | `PrintStream(OutputStream output)` 这将创建一个新的打印流。 |
| 4 | `PrintStream(OutputStream out, boolean autoFlush)` 这将创建一个新的打印流。 |
| 5 | `PrintStream(OutputStream out, boolean autoFlush, String encoding)` 这将创建一个新的打印流。 |
| 6 | `PrintStream(String filename)` 这将创建一个具有指定文件名的新打印流，无需自动行刷新。 |
| 7 | `PrintStream(String filename, String csn)` 这将创建一个具有指定文件名和字符集的新打印流，无需自动行刷新。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `PrintStream append(char c)` 此方法将指定的字符附加到此输出流。 |
| 2 | `PrintStream append(CharSequence csq)` 此方法将指定的字符序列附加到此输出流。 |
| 3 | `PrintStream append(CharSequence csq, int start, int end)` 此方法将指定字符序列的子序列附加到此输出流。 |
| 4 | `boolean checkError()` 此方法刷新流并检查其错误状态。 |
| 5 | `protected void clearError()` 此方法清除该流的内部错误状态。 |
| 6 | `void close()` 该方法关闭流。 |
| 7 | `void flush()` 此方法刷新流。 |
| 8 | `PrintStream format(Locale l, String format, Object... args)` 此方法使用指定的格式字符串和参数将格式化字符串写入此输出流。 |
| 9 | `PrintStream format(String format, Object... args)` 此方法使用指定的格式字符串和参数将格式化字符串写入此输出流。 |
| 10 | `void print(boolean b)` 该方法打印一个布尔值。 |
| 11 | `void print(char c)` 该方法打印一个字符。 |
| 12 | `void print(char[] s)` 此方法打印字符数组。 |
| 13 | `void print(double d)` 此方法打印双精度浮点数。 |
| 14 | `void print(float f)` 该方法打印一个浮点数。 |
| 15 | `void print(int i)` 该方法打印一个整数。 |
| 16 | `void print(long l)` 此方法打印一个长整数。 |
| 17 | `void print(Object obj)` 该方法打印一个对象。 |
| 18 | `void print(String s)` 该方法打印一个字符串。 |
| 19 | `PrintStream printf(Locale l, String format, Object... args)` 这是使用指定的格式字符串和参数将格式化字符串写入此输出流的便捷方法。 |
| 20 | `PrintStream printf(String format, Object... args)` 这是使用指定的格式字符串和参数将格式化字符串写入此输出流的便捷方法。 |
| 21 | `void println()` 此方法通过写入行分隔符字符串来终止当前行。 |
| 22 | `void println(boolean x)` 此方法打印一个布尔值，然后终止该行。 |
| 23 | `void println(char x)` 此方法打印一个字符，然后终止该行。 |
| 24 | `void println(char[] x)` 此方法打印一个字符数组，然后终止该行。 |
| 25 | `void println(double x)` 此方法打印一个双精度值，然后终止该行。 |
| 26 | `void println(float x)` 此方法打印一个浮点数，然后终止该行。 |
| 27 | `void println(int x)` 此方法打印一个整数，然后终止该行。 |
| 28 | `void println(long x)` 此方法打印一个 long，然后终止该行。 |
| 29 | `void println(Object x)` 此方法打印一个对象，然后终止该行。 |
| 30 | `void println(String x)` 此方法打印一个字符串，然后终止该行。 |
| 31 | `protected void setError()` 此方法将流的错误状态设置为 true。 |
| 32 | `void write(byte[] buf, int off, int len)` 此方法将从偏移量 off 开始的指定字节数组中的 len 个字节写入此流。 |
| 33 | `void write(int b)` 此方法将指定的字节写入该流。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.FilterOutputStream`
*   `Java.io.Object`