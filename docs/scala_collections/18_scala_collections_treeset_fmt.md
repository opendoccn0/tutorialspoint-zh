# Scala 集合 - TreeSet

* * *

Scala `Set` 是同一类型的成对不同元素的集合。换句话说，`Set` 是不包含重复元素的集合。`TreeSet` 实现不可变集并保持元素按排序顺序。

## 声明 TreeSet 变量

以下是声明 `TreeSet` 变量的语法。

### 句法

```
var z : TreeSet[String] = TreeSet("Zara","Nuha","Ayan")
```

这里，`z` 被声明为具有三个成员的字符串树集。可以使用如下命令添加值 -

### 命令

```
var myList1: TreeSet[String] = myList + "Naira";
```

## 处理树集

下面是一个示例程序，展示了如何创建、初始化和处理 `TreeSet` -

### 例子

```
import scala.collection.immutable.TreeSet

object Demo {
   def main(args: Array[String]) = {
      var mySet: TreeSet[String] = TreeSet("Zara","Nuha","Ayan");
      // Add an element
      var mySet1: TreeSet[String] = mySet + "Naira";
      // Remove an element
      var mySet2: TreeSet[String] = mySet - "Nuha";
      // Create empty set
      var mySet3: TreeSet[String] = TreeSet.empty[String];
      println(mySet);
      println(mySet1);
      println(mySet2);
      println(mySet3);	  
   }
}
```

将上述程序保存在`Demo.scala`中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo
```

### 输出

```
TreeSet(Ayan, Nuha, Zara)
TreeSet(Ayan, Naira, Nuha, Zara)
TreeSet(Ayan, Zara)
TreeSet()
```