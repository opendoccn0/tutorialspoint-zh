# Scala 集合 - HashSet

* * *

Scala Set 是同一类型的成对不同元素的集合。换句话说，Set 是不包含重复元素的集合。`HashSet` 实现不可变集并使用哈希表。不保留元素插入顺序。

## 声明 HashSet 变量

以下是声明 `HashSet` 变量的语法。

### 句法

```
var z : HashSet[String] = HashSet("Zara","Nuha","Ayan")
```

这里，`z` 被声明为具有三个成员的字符串哈希集。可以使用如下命令添加值 -

### 命令

```
var myList1: HashSet[String] = myList + "Naira";
```

## 处理哈希集

下面是一个示例程序，展示了如何创建、初始化和处理 `HashSet` -

### 例子

```
import scala.collection.immutable.HashSet
object Demo {
   def main(args: Array[String]) = {
      var mySet: HashSet[String] = HashSet("Zara","Nuha","Ayan");
      // Add an element
      var mySet1: HashSet[String] = mySet + "Naira";
      // Remove an element
      var mySet2: HashSet[String] = mySet - "Nuha";
      // Create empty set
      var mySet3: HashSet[String] = HashSet.empty[String];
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
HashSet(Zara, Nuha, Ayan)
HashSet(Zara, Nuha, Ayan, Naira)
HashSet(Zara, Ayan)
HashSet()
```