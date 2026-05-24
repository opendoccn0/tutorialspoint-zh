# Java 8 - 概述

* * *

JAVA 8是JAVA编程语言开发的一个主要功能版本。它的初始版本于 2014 年 3 月 18 日发布。随着 Java 8 的发布，Java 提供了对函数式编程、新的 JavaScript 引擎、用于日期时间操作的新 API、新的流 API 等的支持。

## 新功能

*   **Lambda 表达式**- 为 Java 添加函数处理能力。

*   **方法引用**- 通过名称引用函数，而不是直接调用它们。使用函数作为参数。

*   **默认方法**- 具有默认方法实现的接口。

*   **新工具**- 添加了新的编译器工具和实用程序，例如“jdeps”以找出依赖关系。

*   **Stream API** - 新的流API以促进管道处理。

*   **日期时间 API** - 改进的日期时间 API。

*   **可选**- 强调正确处理空值的最佳实践。

*   **Nashorn，JavaScript 引擎**- 一个基于 Java 的引擎，用于执行 JavaScript 代码。

考虑以下代码片段。

[*现场演示*](http://tpcg.io/bzDpFz) *```
import java.util.Collections;
import java.util.List;
import java.util.ArrayList;
import java.util.Comparator;

public class Java8Tester {

   public static void main(String args[]) {

      List<String> names1 = new ArrayList<String>();
      names1.add("Mahesh ");
      names1.add("Suresh ");
      names1.add("Ramesh ");
      names1.add("Naresh ");
      names1.add("Kalpesh ");

      List<String> names2 = new ArrayList<String>();
      names2.add("Mahesh ");
      names2.add("Suresh ");
      names2.add("Ramesh ");
      names2.add("Naresh ");
      names2.add("Kalpesh ");

      Java8Tester tester = new Java8Tester();
      System.out.println("Sort using Java 7 syntax: ");

      tester.sortUsingJava7(names1);
      System.out.println(names1);
      System.out.println("Sort using Java 8 syntax: ");

      tester.sortUsingJava8(names2);
      System.out.println(names2);
   }

   //sort using java 7
   private void sortUsingJava7(List<String> names) {   
      Collections.sort(names, new Comparator<String>() {
         @Override
         public int compare(String s1, String s2) {
            return s1.compareTo(s2);
         }
      });
   }

   //sort using java 8
   private void sortUsingJava8(List<String> names) {
      Collections.sort(names, (s1, s2) -> s1.compareTo(s2));
   }
}

```

运行程序得到如下结果。

```
Sort using Java 7 syntax:
[ Kalpesh Mahesh Naresh Ramesh Suresh ]
Sort using Java 8 syntax:
[ Kalpesh Mahesh Naresh Ramesh Suresh ]

```

这里的**sortUsingJava8()**方法使用排序函数并以 lambda 表达式作为参数来获取排序标准。*