# 使用 Octet 类实现 Ennead

## 问题描述

如何使用 `Octet` 类实现 `Ennead` 类？

## 例子

下面的例子展示了如何完成上述任务。每个元组都有 `add()` 和 `addAtX()` 方法来转换元组。

在`C:\>JavaTuples`中创建一个名为 `TupleTester` 的 java 类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import org.javatuples.Ennead;
import org.javatuples.Octet;
public class TupleTester {
   public static void main(String args[]){
      Octet<Integer, Integer, Integer, Integer, Integer, Integer,
         Integer, Integer> octet = Octet.with(5,6,7,8,9,10,11,12);
      System.out.println(octet);
      Ennead<Integer, Integer, Integer, Integer, Integer, Integer, 
         Integer, Integer, String> ennead = octet.add("test");
      Ennead<String, Integer, Integer, Integer, Integer, Integer, 
         Integer, Integer, Integer> ennead1 = octet.addAt0("test");
      System.out.println(ennead);
      System.out.println(ennead1);
   }
}
```

### 验证结果

使用`javac`编译器编译类，如下所示：

```bash
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行 `TupleTester` 查看结果：

```bash
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

### 输出

验证输出：

```
[5, 6, 7, 8, 9, 10, 11, 12]
[5, 6, 7, 8, 9, 10, 11, 12, test]
[test, 5, 6, 7, 8, 9, 10, 11, 12]
```