# Java NIO - 分散

* * *

我们知道，与 Java 的传统 IO API 相比，Java NIO 是一种针对数据 IO 操作更加优化的 API。Java NIO 提供的另一个额外支持是从通道的多个缓冲区读取/写入数据。这种多次读取写支持称为分散和收集，其中在读取数据的情况下，数据从单个通道分散到多个缓冲区，而在写入数据的情况下，数据从多个缓冲区收集到单个通道。

为了实现从通道的多次读取和写入，Java NIO 提供了 ScatteringByteChannel 和 GatheringByteChannel API 用于读取和写入数据，如下例所示。

## 散射字节通道

**从多个通道读取**- 在此我们将数据从单个通道读取到多个缓冲区中。为此，分配多个缓冲区并将其添加到缓冲区类型数组中。然后该数组作为参数传递给 ScatteringByteChannel read() 方法，该方法然后按照缓冲区在数组中出现的顺序从通道写入数据。一旦缓冲区已满，通道就会继续填充下一个缓冲区。

以下示例展示了 Java NIO 中如何执行数据分散

### C:/测试/temp.txt

```
Hello World!

```

```
import java.io.FileInputStream;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.nio.ByteBuffer;
import java.nio.channels.ScatteringByteChannel;

public class ScatterExample {	
   private static String FILENAME = "C:/Test/temp.txt";
   public static void main(String[] args) {
      ByteBuffer bLen1 = ByteBuffer.allocate(1024);
      ByteBuffer bLen2 = ByteBuffer.allocate(1024);
      FileInputStream in;
      try {
         in = new FileInputStream(FILENAME);
         ScatteringByteChannel scatter = in.getChannel();
         scatter.read(new ByteBuffer[] {bLen1, bLen2});
         bLen1.position(0);
         bLen2.position(0);
         int len1 = bLen1.asIntBuffer().get();
         int len2 = bLen2.asIntBuffer().get();
         System.out.println("Scattering : Len1 = " + len1);
         System.out.println("Scattering : Len2 = " + len2);
      } 
      catch (FileNotFoundException exObj) {
         exObj.printStackTrace();
      }
      catch (IOException ioObj) {
         ioObj.printStackTrace();
      }
   }
}

```

## 输出

```
Scattering : Len1 = 1214606444
Scattering : Len2 = 0

```

最后可以得出结论，Java NIO 中的分散/聚集方法在正确使用时是一种优化和多任务的方法。它允许您将将读取的数据分离到多个存储桶中或组装的繁重工作委托给操作系统毫无疑问，这可以通过避免缓冲区复制来节省时间并更有效地使用操作系统，并减少需要编写和调试的代码量。