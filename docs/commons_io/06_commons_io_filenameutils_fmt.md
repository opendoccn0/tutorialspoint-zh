# Apache Commons IO - FilenameUtils

提供在不使用文件对象的情况下处理文件名的方法。它以类似的方式在不同的操作系统上工作。此类解决从基于 Windows 的开发机器迁移到基于 Unix 的生产机器时出现的问题。

## 类别声明

以下是`org.apache.commons.io.FilenameUtils`类的声明-

```
public class FilenameUtils
   extends Object
```

## FilenameUtils 的特点

此类定义文件名中的六个组成部分。考虑一个示例位置`C:\dev\project\file.txt`。那么组件是 -

*   前缀 - `C:\`
*   相对路径 - `dev\project\`
*   绝对路径 - `C:\dev\project\`
*   名称 - `file.txt`
*   基本名称 - `file`
*   扩展名 - `txt`

要标识目录，请在文件名中添加分隔符。

## FilenameUtils 类的示例

下面给出了 FilenameUtils 类的示例 -

**IOTester.java**

```
import java.io.IOException;
import org.apache.commons.io.FilenameUtils;

public class IOTester {
   public static void main(String[] args) {
      try {
         //Using FilenameUtils
         usingFilenameUtils();
      } catch(IOException e) {
         System.out.println(e.getMessage());
      }
   }

   public static void usingFilenameUtils() throws IOException {
      String path = "C:\\dev\\project\\file.txt";
      System.out.println("Full Path: " +FilenameUtils.getFullPath(path));
      System.out.println("Relative Path: " +FilenameUtils.getPath(path));
      System.out.println("Prefix: " +FilenameUtils.getPrefix(path));
      System.out.println("Extension: " + FilenameUtils.getExtension(path));
      System.out.println("Base: " + FilenameUtils.getBaseName(path));
      System.out.println("Name: " + FilenameUtils.getName(path));

      String filename = "C:/commons/io/../lang/project.xml";
      System.out.println("Normalized Path: " + FilenameUtils.normalize(filename));
   }
}
```

## 输出

它将打印以下结果。

```
Full Path: C:\dev\project\
Relative Path: dev\project\
Prefix: C:\
Extension: txt
Base: file
Name: file.txt
Normalized Path: C:\commons\lang\project.xml
```