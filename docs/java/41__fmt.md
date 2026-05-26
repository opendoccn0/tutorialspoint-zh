# Java.io.PrintWriter 类

## 介绍

`Java.io.PrintWriter`类将对象的格式化表示形式打印到文本输出流。

## 类声明

以下是`Java.io.PrintWriter`类的声明：

```java
public class PrintWriter
   extends Writer
```

## 字段

以下是`Java.io.PrintWriter`类的字段：

*   `protected Writer out` - 这是此`PrintWriter`的字符输出流。
*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| No. | 构造函数及描述 |
| :-- | :-- |
| 1 | `PrintWriter(File file)` 这将使用指定的文件创建一个新的`PrintWriter`，无需自动行刷新。 |
| 2 | `PrintWriter(File file, String csn)` 这将创建一个具有指定文件和字符集的新`PrintWriter`，无需自动行刷新。 |
| 3 | `PrintWriter(OutputStream out)` 这会从现有的`OutputStream`创建一个新的`PrintWriter`，而无需自动行刷新。 |
| 4 | `PrintWriter(OutputStream out, boolean autoFlush)` 这将从现有的`OutputStream`创建一个新的`PrintWriter`。 |
| 5 | `PrintWriter(String fileName)` 这将创建一个具有指定文件名的新`PrintWriter`，无需自动行刷新。 |
| 6 | `PrintWriter(String fileName, String csn)` 这将创建一个新的`PrintWriter`，没有自动行刷新，具有指定的文件名和字符集。 |
| 7 | `PrintWriter(Writer out)` 这将创建一个新的`PrintWriter`，但不会自动行刷新。 |
| 8 | `PrintWriter(Writer out, boolean autoFlush)` 这将创建一个新的`PrintWriter`。 |

## 类方法

| No. | 方法及说明 |
| :-- | :-- |
| 1 | [`PrintWriter append(char c)`](/java/io/printwriter_append.htm) 此方法将指定的字符附加到该编写器。 |
| 2 | [`PrintWriter append(CharSequence csq)`](/java/io/printwriter_append_sequence.htm) 此方法将指定的字符序列附加到此编写器。 |
| 3 | [`PrintWriter append(CharSequence csq, int start, int end)`](/java/io/printwriter_append_subsequence.htm) 此方法将指定字符序列的子序列附加到此编写器。 |
| 4 | [`boolean checkError()`](/java/io/printwriter_checkerror.htm) 如果流未关闭，此方法将刷新该流并检查其错误状态。 |
| 5 | `protected void clearError()` 此方法清除该流的错误状态。 |
| 6 | [`void close()`](/java/io/printwriter_close.htm) 此方法关闭流并释放与其关联的所有系统资源。 |
| 7 | [`void flush()`](/java/io/printwriter_flush.htm) 此方法刷新流。 |
| 8 | [`PrintWriter format(Locale l, String format, Object... args)`](/java/io/printwriter_format_locale.htm) 此方法使用指定的格式字符串和参数将格式化字符串写入此编写器。 |
| 9 | [`PrintWriter format(String format, Object... args)`](/java/io/printwriter_format_string.htm) 此方法使用指定的格式字符串和参数将格式化字符串写入此编写器。 |
| 10 | `void print(boolean b)` 该方法打印一个布尔值。 |
| 11 | `void print(char c)` 该方法打印一个字符。 |
| 12 | `void print(char[] s)` 此方法打印字符数组。 |
| 13 | `void print(double d)` 此方法打印双精度浮点数。 |
| 14 | `void print(float f)` 该方法打印一个浮点数。 |
| 15 | `void print(int i)` 该方法打印一个整数。 |
| 16 | `void print(long l)` 此方法打印一个长整数。 |
| 17 | `void print(Object obj)` 该方法打印一个对象。 |
| 18 | `void print(String s)` 该方法打印一个字符串。 |
| 19 | [`PrintWriter printf(Locale l, String format, Object... args)`](/java/io/printwriter_printf_locale.htm) 这是使用指定的格式字符串和参数将格式化字符串写入此编写器的便捷方法。 |
| 20 | [`PrintWriter printf(String format, Object... args)`](/java/io/printwriter_printf_string.htm) 这是使用指定的格式字符串和参数将格式化字符串写入此编写器的便捷方法。 |
| 21 | [`void println()`](/java/io/printwriter_println.htm) 此方法通过写入行分隔符字符串来终止当前行。 |
| 22 | [`void println(boolean x)`](/java/io/printwriter_println_boolean.htm) 此方法打印一个布尔值，然后终止该行。 |
| 23 | [`void println(char x)`](/java/io/printwriter_println_char.htm) 此方法打印一个字符，然后终止该行。 |
| 24 | [`void println(char[] x)`](/java/io/printwriter_println_char_array.htm) 此方法打印一个字符数组，然后终止该行。 |
| 25 | [`void println(double x)`](/java/io/printwriter_println_double.htm) 此方法打印一个双精度浮点数，然后终止该行。 |
| 26 | [`void println(float x)`](/java/io/printwriter_println_float.htm) 此方法打印一个浮点数，然后终止该行。 |
| 27 | [`void println(int x)`](/java/io/printwriter_println_int.htm) 此方法打印一个整数，然后终止该行。 |
| 28 | [`void println(long x)`](/java/io/printwriter_println_long.htm) 此方法打印一个长整数，然后终止该行。 |
| 29 | [`void println(Object x)`](/java/io/printwriter_println_object.htm) 此方法打印一个对象，然后终止该行。 |
| 30 | [`void println(String x)`](/java/io/printwriter_println_string.htm) 此方法打印一个字符串，然后终止该行。 |
| 31 | `protected void setError()` 该方法表明发生了错误。 |
| 32 | [`void write(char[] buf)`](/java/io/printwriter_write_char.htm) 该方法写入一个字符数组。 |
| 33 | [`void write(char[] buf, int off, int len)`](/java/io/printwriter_write_char_len.htm) 此方法写入字符数组的一部分。 |
| 34 | [`void write(int c)`](/java/io/printwriter_write_int.htm) 此方法写入单个字符。 |
| 35 | [`void write(String s)`](/java/io/printwriter_write_string.htm) 该方法写入一个字符串。 |
| 36 | [`void write(String s, int off, int len)`](/java/io/printwriter_write_string_len.htm) 此方法写入字符串的一部分。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Object`