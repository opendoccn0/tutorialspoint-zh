# Java.io.Console 类

## 介绍

`Java.io.Console`类提供了访问与当前 Java 虚拟机关联的基于字符的控制台设备（如果有）的方法。

## 类声明

以下是`Java.io.Console`类的声明：

```
public final class Console
   extends Object
      implements Flushable
```

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`flush()`](/java/io/console_flush.htm) 此方法刷新控制台并强制立即写入任何缓冲的输出。 |
| 2 | [`format(String fmt, Object... args)`](/java/io/console_format.htm) 此方法使用指定的格式字符串和参数将格式化字符串写入此控制台的输出流。 |
| 3 | [`printf(String format, Object... args)`](/java/io/console_printf.htm) 此方法用于使用指定的格式字符串和参数将格式化字符串写入此控制台的输出流。 |
| 4 | [`reader()`](/java/io/console_reader.htm) 此方法检索与此控制台关联的唯一`Reader`对象。 |
| 5 | [`readLine()`](/java/io/console_readline.htm) 此方法从控制台读取一行文本。 |
| 6 | [`readLine(String fmt, Object... args)`](/java/io/console_readline_formatted.htm) 此方法提供格式化提示，然后从控制台读取一行文本。 |
| 7 | [`readPassword()`](/java/io/console_readpassword.htm) 此方法从控制台读取密码或密码短语，并禁用回显。 |
| 8 | [`readPassword(String fmt, Object... args)`](/java/io/console_readpassword_formatted.htm) 此方法提供格式化提示，然后从控制台读取密码或密码短语并禁用回显。 |
| 9 | [`writer()`](/java/io/console_writer.htm) 此方法检索与此控制台关联的唯一`PrintWriter`对象。 |

## 继承的方法

该类继承了以下类的方法：

* `java.io.Object`