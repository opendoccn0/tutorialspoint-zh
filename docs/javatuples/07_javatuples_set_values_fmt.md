# JavaTuples - 设置值

元组具有 `setAtX()` 方法来设置特定索引处的值。例如 `Triplet` 类具有以下方法。

*   `setAt0()` - 在索引 0 处设置值。
*   `setAt1()` - 在索引 1 处设置值。
*   `setAt2()` - 在索引 2 处设置值。

## 特征

*   元组是不可变的。每个 `setAtX()` 返回一个新元组，用于查看更新后的值。
*   可以使用 `setAtX()` 方法更改元组位置的类型。

## 例子

让我们看看 JavaTuples 的实际应用。在这里，我们将了解如何使用各种方式在元组中设置值。

在 `C:\>JavaTuples` 中创建一个名为 `TupleTester` 的 java 类文件。

*文件：`TupleTester.java`*

```java
package com.tutorialspoint;
import org.javatuples.Pair;
public class TupleTester {
   public static void main(String args[]){
      //Create using with() method
      Pair<String, Integer> pair = Pair.with("Test", Integer.valueOf(5));   
      Pair<String, Integer> pair1 = pair.setAt0("Updated Value");
      System.out.println("Original Pair: " + pair);
      System.out.println("Updated Pair:" + pair1);
      Pair<String, String> pair2 = pair.setAt1("Changed Type");
      System.out.println("Original Pair: " + pair);
      System.out.println("Changed Pair:" + pair2);
   }
}
```

### 验证结果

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
Original Pair: [Test, 5]
Updated Pair:[Updated Value, 5]
Original Pair: [Test, 5]
Changed Pair:[Test, Changed Type]
```