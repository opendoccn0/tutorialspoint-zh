# 使用单元类实现 Pair

* * *

## 问题描述

如何使用Unit类实现Pair类？

## 例子

下面的例子展示了如何完成上述任务。每个元组都有 add() 和 addAtX() 方法来转换元组。

**在C:\>JavaTuples**中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
package com.tutorialspoint;
import org.javatuples.Pair;
import org.javatuples.Unit;
public class TupleTester {
   public static void main(String args[]){
      Unit<Integer> unit = Unit.with(5);
      System.out.println(unit);
      Pair<Integer, String> pair = unit.add("test");
      Pair<String, Integer> pair1 = unit.addAt0("test");
      System.out.println(pair);
      System.out.println(pair1);
   }
}

```

**验证结果**

**使用javac**编译器编译类，如下所示 -

```
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java

```

现在运行 TupleTester 查看结果 -

```
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester

```

## 输出

验证输出

```
[5]
[5, test]
[test, 5]

```