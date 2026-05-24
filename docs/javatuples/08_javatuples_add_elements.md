# JavaTuples - 添加元素

* * *

元组在其末尾有 add() 方法，它也会更改元组的类型。例如，向 Triplet 元组添加一个元素会将其转换为 Quartet 元组。

```
Quartet<String,String,String,String> quartet = triplet.add("Test");

```

元组还具有 addAtX() 方法，用于在从 0 开始的特定索引处添加位置。

```
Quartet<String,String,String,String> quartet = triplet.addAt1("Test");

```

元组可以使用 addAtX() 方法添加多个元素。

```
Quartet<String,String,String,String> quartet = pair.addAt1("Test1", "Test2");

```

元组也可以使用 addAtX() 方法添加元组。

```
Quartet<String,String,String,String> quartet = pair.addAt1(pair1);

```

## 例子

让我们看看 JavaTuples 的实际应用。在这里，我们将了解如何使用各种方式在元组中添加值。

**在C:\>JavaTuples**中创建一个名为 TupleTester 的 java 类文件。

*文件：TupleTester.java*

```
package com.tutorialspoint;
import org.javatuples.Pair;
import org.javatuples.Quartet;
import org.javatuples.Quintet;
import org.javatuples.Triplet;
public class TupleTester {
   public static void main(String args[]){
      Pair<String, Integer> pair = Pair.with("Test", Integer.valueOf(5));   
      Triplet<String, Integer, String> triplet = pair.add("Test2");
      Quartet<String, String, Integer, String> quartet = triplet.addAt1("Test1");
      Quintet<String, Integer, String, String, Integer> quintet = triplet.add(pair);
      System.out.println("Pair: " + pair);
      System.out.println("Triplet:" + triplet);
      System.out.println("Quartet:" + quartet);
      System.out.println("Quintet:" + quintet);     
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
Pair: [Test, 5]
Triplet:[Test, 5, Test2]
Quartet:[Test, Test1, 5, Test2]
Quintet:[Test, 5, Test2, Test, 5]

```