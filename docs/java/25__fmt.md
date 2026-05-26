# Java.io.InputStreamReader 类

## 介绍

`Java.io.InputStreamReader`类是从字节流到字符流的桥梁。它读取字节并使用指定的字符集将其解码为字符。

## 类声明

以下是`Java.io.InputStreamReader`类的声明：

```java
public class InputStreamReader extends Reader
```

## 字段

以下是`Java.io.InputStreamReader`类的字段：

*   `protected Object lock` - 这是用于同步该流上的操作的对象。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `InputStreamReader(InputStream in)` 这将创建一个使用默认字符集的`InputStreamReader`。 |
| 2 | `InputStreamReader(InputStream in, Charset cs)` 这将创建一个使用给定字符集的`InputStreamReader`。 |
| 3 | `InputStreamReader(InputStream in, CharsetDecoder dec)` 这将创建一个使用给定字符集解码器的`InputStreamReader`。 |
| 4 | `InputStreamReader(InputStream in, String charsetName)` 这将创建一个使用命名字符集的`InputStreamReader`。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `void close()` 此方法关闭流并释放与其关联的所有系统资源。 |
| 2 | `String getEncoding()` 此方法返回该流所使用的字符编码的名称。 |
| 3 | `int read()` 该方法读取单个字符。 |
| 4 | `int read(char[] cbuf, int offset, int length)` 此方法将字符读入数组的一部分。 |
| 5 | `boolean ready()` 此方法告知该流是否已准备好读取。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.Reader`
*   `Java.io.Object`