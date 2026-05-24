# JavaTuples - 删除元素

* * *

元组具有removeAtX()方法来删除特定索引处的值。例如 Triplet 类具有以下方法。

*   **removeAt0()** - 删除索引 0 处的值并返回结果元组。

*   **removeAt1()** - 删除索引 1 处的值并返回结果元组。

*   **removeAt2()** - 删除索引 2 处的值并返回结果元组。

删除一个元素会返回一个新的元组。

## 例子

让我们看看 JavaTuples 的实际应用。在这里我们将看到如何删除元组中的值。

**在C:\>JavaTuples**中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
package com.tutorialspoint;
import org.javatuples.Pair;
import org.javatuples.Triplet;
public class TupleTester {
   public static void main(String args[]){
      Triplet<String, Integer, String> triplet = Triplet.with(
         "Test1", Integer.valueOf(5), "Test2"
      );
      Pair<String, Integer> pair = triplet.removeFrom2();
      System.out.println("Triplet:" + triplet);
      System.out.println("Pair: " + pair);  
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
Triplet:[Test1, 5, Test2]
Pair: [Test1, 5]

```