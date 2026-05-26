# Java.io.异常

## 介绍

`java.io`包通过数据流、序列化和文件系统提供系统输入和输出。

## 接口概要

| 编号 | 接口及说明 |
| :--- | :--- |
| 1 | `CharConversionException`：这是字符转换异常的基类。 |
| 2 | `EOFException`：这些信号表明输入期间意外到达文件结尾或流结尾。 |
| 3 | `FileNotFoundException`：这些信号表明尝试打开指定路径名表示的文件失败。 |
| 4 | `InterruptedIOException`：这是 I/O 操作已中断的信号。 |
| 5 | `InvalidClassException`：当序列化运行时检测到类存在以下问题之一时，会引发此错误。 |
| 6 | `InvalidObjectException`：这表明一个或多个反序列化对象未通过验证测试。 |
| 7 | `IOException`：这些是发生某种 I/O 异常的信号。 |
| 8 | `NotActiveException`：当序列化或反序列化未激活时会抛出此错误。 |
| 9 | `NotSerializableException`：当实例需要具有可序列化接口时，会抛出此异常。 |
| 10 | `ObjectStreamException`：这是特定于 Object Stream 类的所有异常的超类。 |
| 11 | `OptionalDataException`：这是一个异常，表示由于未读取的原始数据或属于流中序列化对象的数据结尾而导致对象读取操作失败。 |
| 12 | `StreamCorruptedException`：当从对象流读取的控制信息违反内部一致性检查时，会抛出此错误。 |
| 13 | `SyncFailedException`：这些是同步操作失败的信号。 |
| 14 | `UnsupportedEncodingException`：不支持此字符编码。 |
| 15 | `UTFDataFormatException`：这表示已在数据输入流中或由任何实现数据输入接口的类读取了修改后的 UTF-8 格式的格式错误的字符串。 |
| 16 | `WriteAbortedException`：这是在写入操作期间引发了 `ObjectStreamException` 之一的信号。 |