# C# - 文件 I/O

文件是存储在磁盘中的具有特定名称和目录路径的数据集合。当打开文件进行读取或写入时，它就变成了`流`。

流基本上是通过通信路径的字节序列。主要有两个流：`输入流`和`输出流`。`输入流`用于从文件读取数据（读操作），`输出流`用于写入文件（写操作）。

## C# I/O 类

`System.IO` 命名空间具有各种类，用于对文件执行多种操作，例如创建和删除文件、读取或写入文件、关闭文件等。

下表显示了 `System.IO` 命名空间中一些常用的非抽象类 -

| 先生。 | I/O 类别和描述 |
| :--- | :--- |
| 1 | `BinaryReader` 从二进制流中读取原始数据。 |
| 2 | `BinaryWriter` 以二进制格式写入原始数据。 |
| 3 | `BufferedStream` 字节流的临时存储。 |
| 4 | `Directory` 帮助操作目录结构。 |
| 5 | `DirectoryInfo` 用于对目录执行操作。 |
| 6 | `DriveInfo` 提供驱动器的信息。 |
| 7 | `File` 帮助操作文件。 |
| 8 | `FileInfo` 用于对文件执行操作。 |
| 9 | `FileStream` 用于读取和写入文件中的任何位置。 |
| 10 | `MemoryStream` 用于随机访问存储在内存中的流数据。 |
| 11 | `Path` 对路径信息进行操作。 |
| 12 | `StreamReader` 用于从字节流中读取字符。 |
| 13 | `StreamWriter` 用于将字符写入流。 |
| 14 | `StringReader` 用于从字符串缓冲区读取。 |
| 15 | `StringWriter` 用于写入字符串缓冲区。 |

## 文件流类

`System.IO` 命名空间中的 `FileStream` 类有助于读取、写入和关闭文件。该类派生自抽象类 `Stream`。

您需要创建一个 `FileStream` 对象来创建新文件或打开现有文件。创建 `FileStream` 对象的语法如下 -

```csharp
FileStream <object_name> = new FileStream( <file_name>, <FileMode Enumerator>,
   <FileAccess Enumerator>, <FileShare Enumerator>);
```

例如，我们创建一个 `FileStream` 对象 `F` 来读取名为 `example.txt` 的文件，如下所示 -

```csharp
FileStream F = new FileStream("sample.txt", FileMode.Open, FileAccess.Read,
   FileShare.Read);
```

| 先生。 | 参数及说明 |
| :--- | :--- |
| 1 | `FileMode` 枚举器定义了打开文件的各种方法。`FileMode` 枚举器的成员是 -
*   `Append` - 它打开一个现有文件并将光标放在文件末尾，或者如果文件不存在则创建该文件。
*   `Create` - 它创建一个新文件。
*   `CreateNew` - 它指定操作系统应该创建一个新文件。
*   `Open` - 它打开一个现有文件。
*   `OpenOrCreate` - 它指定操作系统应该打开一个文件（如果存在），否则应该创建一个新文件。
*   `Truncate` - 它打开一个现有文件并将其大小截断为零字节。 |
| 2 | `FileAccess` 枚举器具有成员：`Read`、`ReadWrite` 和 `Write`。 |
| 3 | `FileShare` 枚举器具有以下成员 -
*   `Inheritable` - 它允许文件句柄将继承传递给子进程
*   `None` - 它拒绝共享当前文件
*   `Read` - 它允许打开文件进行读取。
*   `ReadWrite` - 它允许打开文件进行读取和写入
*   `Write` - 它允许打开文件进行写入 |

## 例子

以下程序演示了 `FileStream` 类的使用 -

[现场演示](http://tpcg.io/hnFN0I)

```csharp
using System;
using System.IO;

namespace FileIOApplication {
   class Program {
      static void Main(string[] args) {
         FileStream F = new FileStream("test.dat", FileMode.OpenOrCreate, 
            FileAccess.ReadWrite);

         for (int i = 1; i <= 20; i++) {
            F.WriteByte((byte)i);
         }
         F.Position = 0;
         for (int i = 0; i <= 20; i++) {
            Console.Write(F.ReadByte() + " ");
         }
         F.Close();
         Console.ReadKey();
      }
   }
}
```

当上面的代码被编译并执行时，它会产生以下结果 -

```text
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 -1
```

## C# 中的高级文件操作

前面的示例提供了 C# 中的简单文件操作。然而，要利用 C# `System.IO` 类的强大功能，您需要了解这些类的常用属性和方法。

| 先生。 | 主题和描述 |
| :--- | :--- |
| 1 | [读取和写入文本文件](/csharp/csharp_text_files.htm "C# 文本文件") 它涉及读取和写入文本文件。`StreamReader` 和 `StreamWriter` 类有助于完成它。 |
| 2 | [读取和写入二进制文件](/csharp/csharp_binary_files.htm "C# 二进制文件") 它涉及读取和写入二进制文件。`BinaryReader` 和 `BinaryWriter` 类有助于完成此任务。 |
| 3 | [操作 Windows 文件系统](/csharp/csharp_windows_file_system.htm "C# Windows 文件系统") 它使 C# 程序员能够浏览和定位 Windows 文件和目录。 |