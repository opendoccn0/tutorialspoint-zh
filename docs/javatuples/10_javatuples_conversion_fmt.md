# Java元组 - 转换

## 元组到列表/数组

元组可以转换为列表/数组，但以类型安全为代价，转换后的列表是`List<Object>`/`Object[]`类型。

```java
List<Object> list = triplet.toList();
Object[] array = triplet.toArray();
```

## 集合/数组到元组

集合可以使用`fromCollection()`方法转换为元组，数组可以使用`fromArray()`方法转换为元组。

```java
Pair<String, Integer> pair = Pair.fromCollection(list);
Quartet<String,String,String,String> quartet = Quartet.fromArray(array);
```

如果数组/集合的大小与元组的大小不同，则会发生`IllegalArgumentException`。

```java
Exception in thread "main" java.lang.IllegalArgumentException: 
Array must have exactly 4 elements in order to create a Quartet. Size is 5
   at ...
```

### 例子

让我们看看`JavaTuples`的实际应用。在这里，我们将了解如何将元组转换为列表/数组，反之亦然。

在`C:\>JavaTuples`中创建一个名为`TupleTester`的`java`类文件。

*文件：TupleTester.java*

```java
package com.tutorialspoint;
import java.util.List;
import org.javatuples.Quartet;
import org.javatuples.Triplet;
public class TupleTester {
   public static void main(String args[]){
      Triplet<String, Integer, String> triplet = Triplet.with(
         "Test1", Integer.valueOf(5), "Test2"
      );
      List<Object> list = triplet.toList();
      Object[] array = triplet.toArray();
      System.out.println("Triplet:" + triplet);
      System.out.println("List: " + list);  
      System.out.println();
      for(Object object: array) {
         System.out.print(object + " " );
      }
      System.out.println();
      String[] strArray = new String[] {"a", "b" , "c" , "d"};
      Quartet<String, String, String, String> quartet = Quartet.fromArray(strArray);
      System.out.println("Quartet:" + quartet);      
   }
}
```

**验证结果**

使用`javac`编译器编译类，如下所示：

```bash
C:\JavaTuples>javac -cp javatuples-1.2.jar ./com/tutorialspoint/TupleTester.java
```

现在运行`TupleTester`查看结果：

```bash
C:\JavaTuples>java  -cp .;javatuples-1.2.jar com.tutorialspoint.TupleTester
```

### 输出

验证输出：

```text
Triplet:[Test1, 5, Test2]
List: [Test1, 5, Test2]

Test1 5 Test2 
Quartet:[a, b, c, d]
```