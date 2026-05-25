# Scala 集合 - ListBuffer

* * *

Scala 提供了一种数据结构**ListBuffer**，在添加/删除列表中的元素时，它比 List 更高效。它提供了在列表中添加元素的方法。

## 声明 ListBuffer 变量

以下是声明 ListBuffer 变量的语法。

### 句法

```
var z = ListBuffer[String]()

```

这里，z 被声明为字符串列表缓冲区，最初为空。可以使用如下命令添加值 -

### 命令

```
z += "Zara";
z += "Nuha";
z += "Ayan";

```

## 处理列表缓冲区

下面是一个示例程序，展示了如何创建、初始化和处理 ListBuffer -

### 例子

```
import scala.collection.mutable.ListBuffer 
object Demo {
   def main(args: Array[String]) = {
      var myList = ListBuffer("Zara","Nuha","Ayan")
      println(myList);
      // Add an element
      myList += "Welcome";
      // Add two element
      myList += ("To", "Tutorialspoint");
      println(myList);
      // Remove an element
      myList -= "Welcome";
      // print second element
      println(myList(1));
   }
}

```

将上述程序保存在**Demo.scala**中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo

```

### 输出

```
ListBuffer(Zara, Nuha, Ayan)
ListBuffer(Zara, Nuha, Ayan, Welcome, To, Tutorialspoint)
Nuha

```