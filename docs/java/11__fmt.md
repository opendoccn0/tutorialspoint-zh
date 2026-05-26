# Java.io.DataInputStream 类

## 介绍

`Java.io.DataInputStream`类允许应用程序以与机器无关的方式从底层输入流读取原始 Java`数据`类型。以下是有关`DataInputStream`的要点：

*   应用程序使用数据输出流写入数据，稍后可由数据输入流读取。
*   `DataInputStream`对于多线程访问不一定是安全的。线程安全是可选的，并且是此类中方法的用户的责任。

## 类声明

`以下是Java.io.DataInputStream类的声明-`

```
public class DataInputStream
   extends FilterInputStream
      implements DataInput
```

## 字段

`以下是Java.io.DataInputStream类的字段-`

*   `protected InputStream in` - 这是要过滤的输入流。

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | `DataInputStream(InputStream in)` 这将创建一个使用指定的底层`InputStream`的`DataInputStream`。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | [`int read(byte[] b)`](/java/io/datainputstream_read.htm) 该方法从包含的输入流中读取一定数量的字节并将它们存储到缓冲区数组`b`中。 |
| 2 | [`int read(byte[] b, int off, int len)`](/java/io/datainputstream_read_len.htm) 此方法将最多`len`个字节的数据从包含的输入流读取到字节数组中。 |
| 3 | [`boolean readBoolean()`](/java/io/datainputstream_readboolean.htm) 此方法读取一个输入字节，如果该字节非零则返回`true`，如果该字节为零则返回`false`。 |
| 4 | [`byte readByte()`](/java/io/datainputstream_readbyte.htm) 此方法读取并返回一个输入字节。 |
| 5 | [`char readChar()`](/java/io/datainputstream_raedchar.htm) 此方法读取两个输入字节并返回一个`char`值。 |
| 6 | [`double readDouble()`](/java/io/datainputstream_readdouble.htm) 此方法读取八个输入字节并返回一个`double`值。 |
| 7 | [`float readFloat()`](/java/io/datainputstream_readfloat.htm) 此方法读取四个输入字节并返回一个`float`值。 |
| 8 | [`void readFully(byte[] b)`](/java/io/datainputstream_readfully.htm) 此方法从输入流中读取一些字节并将它们存储到缓冲区数组`b`中。 |
| 9 | [`void readFully(byte[] b, int off, int len)`](/java/io/datainputstream_readfully_len.htm) 此方法从输入流读取`len`个字节。 |
| 10 | [`int readInt()`](/java/io/datainputstream_readint.htm) 此方法读取四个输入字节并返回一个`int`值。 |
| 11 | [`long readLong()`](/java/io/datainputstream_readlong.htm) 此方法读取八个输入字节并返回一个`long`值。 |
| 12 | [`short readShort()`](/java/io/datainputstream_readshort.htm) 此方法读取两个输入字节并返回一个`short`值。 |
| 13 | [`int readUnsignedByte()`](/java/io/datainputstream_readunsignedbyte.htm) 此方法读取一个输入字节，将其零扩展为`int`类型，然后返回结果，因此该结果的范围为 0 到 255。 |
| 14 | [`int readUnsignedShort()`](/java/io/datainputstream_readunsignedshort.htm) 此方法读取两个输入字节并返回 0 到 65535 范围内的`int`值。 |
| 15 | [`String readUTF()`](/java/io/datainputstream_readutf.htm) 此方法读取已使用修改后的 UTF-8 格式编码的字符串。 |
| 16 | [`static String readUTF(DataInput in)`](/java/io/datainputstream_readutf_in.htm) 此方法从流中读取以修改后的 UTF-8 格式编码的 Unicode 字符串表示形式；然后该字符串作为`String`返回。 |
| 17 | [`int skipBytes(int n)`](/java/io/datainputstream_skipbytes.htm) 此方法尝试从输入流中跳过`n`个字节的数据，并丢弃跳过的字节。 |

## 继承的方法

该类继承了以下类的方法：

*   `Java.io.FilterInputStream`
*   `Java.io.Object`