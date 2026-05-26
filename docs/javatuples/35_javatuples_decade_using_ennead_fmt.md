# 使用 Ennead 类实现 Decade

## 问题描述

如何使用`Ennead`类实现`Decade`类？

## 例子

下面的例子展示了如何完成上述任务。每个元组都有`add()`和`addAtX()`方法来转换元组。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的java类文件。

*文件：`TupleTester.java`*

```java
package com.tutorialspoint;
import org.javatuples.Decade;
import org.javatuples.Ennead;
public class TupleTester {
   public static void main(String args[]){
      Ennead<Integer, Integer, Integer, Integer, Integer, Integer,
         Integer, Integer, Integer> ennead = Ennead.with(5,6,7,8,9,10,11,12,13);
      System.out.println(ennead);
      Decade<Integer, Integer, Integer, Integer, Integer, Integer, 
         Integer, Integer, Integer, String> decade = ennead.add("test");

      Decade<String, Integer, Integer, Integer, Integer, Integer, 
         Integer, Integer, Integer, Integer> decade1 = ennead.addAt0("test");

      System.out.println(decade);
      System.out.println(decade1);
   }
}
```

### 验证结果

使用`javac`编译器编译类，如下所示：

```bash
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行`TupleTester`查看结果：

```bash
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

## 输出

### 验证输出

```
[5, 6, 7, 8, 9, 10, 11, 12, 13]
[5, 6, 7, 8, 9, 10, 11, 12, 13, test]
[test, 5, 6, 7, 8, 9, 10, 11, 12, 13]
```