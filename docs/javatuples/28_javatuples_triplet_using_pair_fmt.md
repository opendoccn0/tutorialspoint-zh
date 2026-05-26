# 使用 Pair 类实现三元组

## 问题描述

如何使用 Pair 类实现 Triplet 类？

## 例子

下面的例子展示了如何完成上述任务。每个元组都有 `add()` 和 `addAt0()` 方法来转换元组。

在 `C:\>JavaTuples` 中创建一个名为 `TupleTester` 的 java 类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import org.javatuples.Triplet;
import org.javatuples.Pair;
public class TupleTester {
   public static void main(String args[]){
      Pair<Integer, Integer> pair = Pair.with(5,6);
      System.out.println(pair);
      Triplet<Integer, Integer, String> triplet = pair.add("test");
      Triplet<String, Integer, Integer> triplet1 = pair.addAt0("test");
      System.out.println(triplet);
      System.out.println(triplet1);
   }
}
```

**验证结果**

使用 `javac` 编译器编译类，如下所示：

```bash
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行 `TupleTester` 查看结果：

```bash
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

## 输出

验证输出：

```
[5, 6]
[5, 6, test]
[test, 5, 6]
```