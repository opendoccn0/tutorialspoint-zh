# Scala 集合 - ListSet

* * *

Scala Set 是同一类型的成对不同元素的集合。换句话说，Set 是不包含重复元素的集合。ListSet 实现不可变集并使用列表结构。存储元素时保留元素插入顺序。

## 声明 ListSet 变量

以下是声明 ListSet 变量的语法。

### 句法

```
var z : ListSet[String] = ListSet("Zara","Nuha","Ayan")

```

这里，z 被声明为具有三个成员的字符串列表集。可以使用如下命令添加值 -

### 命令

```
var myList1: ListSet[String] = myList + "Naira";

```

## 处理列表集

下面是一个示例程序，展示了如何创建、初始化和处理 ListSet -

### 例子

```
import scala.collection.immutable.ListSet
object Demo {
   def main(args: Array[String]) = {
      var myList: ListSet[String] = ListSet("Zara","Nuha","Ayan");
      // Add an element
      var myList1: ListSet[String] = myList + "Naira";
      // Remove an element
      var myList2: ListSet[String] = myList - "Nuha";
      // Create empty set
      var myList3: ListSet[String] = ListSet.empty[String];
      println(myList);
      println(myList1);
      println(myList2);
      println(myList3);	  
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
ListSet(Zara, Nuha, Ayan)
ListSet(Zara, Nuha, Ayan, Naira)
ListSet(Zara, Ayan)
ListSet()

```