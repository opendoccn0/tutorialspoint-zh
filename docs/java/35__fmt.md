# Java.io.OutputStreamWriter 类

## 介绍

`Java.io.OutputStreamWriter`类是字符流到字节流的桥梁。写入其中的字符使用指定的字符集编码为字节。

## 类声明

以下是`Java.io.OutputStreamWriter`类的声明：

```
public class OutputStreamWriter
   extends Writer
```

## 字段

以下是`Java.io.OutputStreamWriter`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `OutputStreamWriter(OutputStream out)` 这将创建一个使用默认字符编码的`OutputStreamWriter`。 |
| 2 | `OutputStreamWriter(OutputStream out, Charset cs)` 这将创建一个使用给定字符集的`OutputStreamWriter`。 |
| 3 | `OutputStreamWriter(OutputStream out, CharsetEncoder enc)` 这将创建一个使用给定字符集编码器的`OutputStreamWriter`。 |
| 4 | `OutputStreamWriter(OutputStream out, String charsetName)` 这将创建一个使用指定字符集的`OutputStreamWriter`。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭流，首先刷新它。 |
| 2 | `void flush()` 此方法刷新流。 |
| 3 | `String getEncoding()` 此方法返回该流所使用的字符编码的名称。 |
| 4 | `void write(char[] cbuf, int off, int len)` 此方法写入字符数组的一部分。 |
| 5 | `void write(int c)` 此方法写入单个字符。 |
| 6 | `void write(String str, int off, int len)` 此方法写入字符串的一部分。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Writer`
*   `Java.io.Object`