# Java.io.ObjectOutputStream 类

## 介绍

`Java.io.ObjectOutputStream`类将 Java 对象的基本数据类型和图形写入`OutputStream`。可以使用`ObjectInputStream`读取（重构）对象。

## 类声明

以下是`Java.io.ObjectOutputStream`类的声明：

```java
public class ObjectOutputStream
   extends OutputStream
      implements ObjectOutput, ObjectStreamConstants
```

## 类构造函数

| 序号 | 构造函数及描述 |
| :--- | :--- |
| 1 | **`protected ObjectOutputStream()`**<br>这为完全重新实现`ObjectOutputStream`的子类提供了一种方法，使其不必分配仅由该`ObjectOutputStream`实现使用的私有数据。 |
| 2 | **`ObjectOutputStream(OutputStream output)`**<br>这将创建一个写入指定`OutputStream`的`ObjectOutputStream`。 |

## 类方法

| 序号 | 方法及说明 |
| :--- | :--- |
| 1 | `[protected void annotateClass(Class<?> cl)](/java/io/objectoutputstream_annotateclass.htm)`<br>子类可以实现此方法以允许类数据存储在流中。 |
| 2 | `[protected void annotateProxyClass(Class<?> cl)](/java/io/objectoutputstream_annotateproxyclass.htm)`<br>子类可以实现此方法以将自定义数据与动态代理类的描述符一起存储在流中。 |
| 3 | `[void close()](/java/io/objectoutputstream_close.htm)`<br>该方法关闭流。 |
| 4 | `[void defaultWriteObject()](/java/io/objectoutputstream_defaultwriteobject.htm)`<br>此方法将当前类的非静态和非瞬态字段写入此流。 |
| 5 | `[protected void drain()](/java/io/objectoutputstream_drain.htm)`<br>此方法会耗尽`ObjectOutputStream`中的所有缓冲数据。 |
| 6 | `[protected boolean enableReplaceObject(boolean enable)](/java/io/objectoutputstream_enablereplaceobject.htm)`<br>此方法使流能够替换流中的对象。 |
| 7 | `[void flush()](/java/io/objectoutputstream_flush.htm)`<br>此方法刷新流。 |
| 8 | `[ObjectOutputStream.PutField putFields()](/java/io/objectoutputstream_putfields.htm)`<br>此方法检索用于缓冲要写入流的持久字段的对象。 |
| 9 | `[protected Object replaceObject(Object obj)](/java/io/objectoutputstream_replaceobject.htm)`<br>此方法将允许`ObjectOutputStream`的受信任子类在序列化期间用一个对象替换另一个对象。 |
| 10 | `[void reset()](/java/io/objectoutputstream_reset.htm)`<br>此方法重置将忽略已写入流的任何对象的状态。 |
| 11 | `[void useProtocolVersion(int version)](/java/io/objectoutputstream_useprotocolversion.htm)`<br>此方法指定写入流时要使用的流协议版本。 |
| 12 | `[void write(byte[] buf)](/java/io/objectoutputstream_write_byte.htm)`<br>该方法写入一个字节数组。 |
| 13 | `[void write(byte[] buf, int off, int len)](/java/io/objectoutputstream_write_byte_len.htm)`<br>此方法写入字节子数组。 |
| 14 | `[void write(int val)](/java/io/objectoutputstream_write.htm)`<br>该方法写入一个字节。 |
| 15 | `[void writeBoolean(boolean val)](/java/io/objectoutputstream_writeboolean.htm)`<br>该方法写入一个布尔值。 |
| 16 | `[void writeByte(int val)](/java/io/objectoutputstream_writebyte.htm)`<br>该方法写入一个 8 位字节。 |
| 17 | `[void writeBytes(String str)](/java/io/objectoutputstream_writebytes.htm)`<br>此方法将字符串写入字节序列。 |
| 18 | `[void writeChar(int val)](/java/io/objectoutputstream_writechar.htm)`<br>该方法写入一个 16 位字符。 |
| 19 | `[void writeChars(String str)](/java/io/objectoutputstream_writechars.htm)`<br>此方法将字符串写入字符序列。 |
| 20 | `[protected void writeClassDescriptor(ObjectStreamClass desc)](/java/io/objectoutputstream_writeclassdescriptor.htm)`<br>此方法将指定的类描述符写入`ObjectOutputStream`。 |
| 21 | `[void writeDouble(double val)](/java/io/objectoutputstream_writedouble.htm)`<br>此方法写入 64 位双精度值。 |
| 22 | `[void writeFields()](/java/io/objectoutputstream_writefields.htm)`<br>此方法将缓冲字段写入流。 |
| 23 | `[void writeFloat(float val)](/java/io/objectoutputstream_writefloat.htm)`<br>此方法写入 32 位浮点数。 |
| 24 | `[void writeInt(int val)](/java/io/objectoutputstream_writeint.htm)`<br>该方法写入一个 32 位`int`。 |
| 25 | `[void writeLong(long val)](/java/io/objectoutputstream_writelong.htm)`<br>该方法写入64位`long`。 |
| 26 | `[void writeObject(Object obj)](/java/io/objectoutputstream_writeobject.htm)`<br>该方法将指定的对象写入`ObjectOutputStream`。 |
| 27 | `[protected void writeObjectOverride(Object obj)](/java/io/objectoutputstream_writeobjectoverride.htm)`<br>子类使用此方法来重写默认的`writeObject`方法。 |
| 28 | `[void writeShort(int val)](/java/io/objectoutputstream_writeshort.htm)`<br>此方法写入 16 位`short`数据。 |
| 29 | `[protected void writeStreamHeader()](/java/io/objectoutputstream_writestreamheader.htm)`<br>提供此方法是为了让子类可以将自己的标头附加或前置到流中。 |
| 30 | `[void writeUnshared(Object obj)](/java/io/objectoutputstream_writeunshared.htm)`<br>此方法将“非共享”对象写入`ObjectOutputStream`。 |

## 继承的方法

该类继承了以下类的方法：

* `Java.io.Object`