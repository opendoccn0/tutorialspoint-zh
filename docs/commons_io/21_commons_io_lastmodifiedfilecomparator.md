# 最后修改文件比较器

* * *

LastModifiedFileComparator 比较两个文件/目录的最后修改日期。它可用于使用文件/目录的上次修改日期对列表或数组进行排序。

## 类别声明

**以下是org.apache.commons.io.comparator.LastModifiedFileComparator**类的声明-

```
public class LastModifiedFileComparator
   extends Object implements Serializable

```

### LastModifiedFileComparator 类的示例

这是我们需要解析的输入文件 -

```
Welcome to TutorialsPoint. Simply Easy Learning.

```

### IOTester.java

```
import java.io.File;
import java.io.FileFilter;
import java.io.IOException;
import java.util.Date;
import org.apache.commons.io.comparator.LastModifiedFileComparator;
import org.apache.commons.io.filefilter.FileFileFilter;
public class IOTester {
   public static void main(String[] args) {
      try {
         usingLastModifiedFileComparator();
      } catch(IOException e) {
         System.out.println(e.getMessage());
      }
   }
   public static void usingLastModifiedFileComparator() throws IOException {
      //get the current directory
      File currentDirectory = new File(".");
      LastModifiedFileComparator comparator = new LastModifiedFileComparator();
      File[] sortedFiles = comparator.sort(currentDirectory.listFiles((FileFilter)FileFileFilter.FILE));
      System.out.println("Sorted By Last Modified date: ");
      for(File file:sortedFiles) {
         System.out.println(file.getName() + ", Modified on: " + new Date(file.lastModified()));
      }
   }
}

```

## 输出

它将打印以下结果。

```
Sorted By Last Modified date:
.project, Modified on: Thu Oct 12 19:06:45 IST 2017
.classpath, Modified on: Mon Nov 20 13:09:55 IST 2017
input.txt, Modified on: Mon Nov 20 19:27:55 IST 2017

```