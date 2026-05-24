# Apache Commons IO - FileSystemUtils

* * *

FileSystemUtils 提供获取磁盘驱动器上可用空间的方法。

## 类别声明

**以下是org.apache.commons.io.FileSystemUtils**类的声明-

```
public class FileSystemUtils
   extends Object

```

## FileSystemUtils 类的示例

下面给出的是 FileSystemUtils 类的示例 -

### IOTester.java

```
import java.io.IOException;
import org.apache.commons.io.FileSystemUtils;
public class IOTester {
   public static void main(String[] args) {
      try {
         System.out.println("Free Space " + FileSystemUtils.freeSpaceKb("C:/") + " Bytes");
      } catch(IOException e) {
         System.out.println(e.getMessage());
      }
   }
}

```

## 输出

它将打印以下结果 -

```
Free Space 61355640 kb

```