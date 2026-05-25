# Scala 集合-矢量

* * *

Scala Vector 是一种通用的不可变数据结构，其中的元素可以随机访问。它通常用于大量数据的收集。

## 声明向量变量

以下是声明 Vector 变量的语法。

### 句法

```
var z : Vector[String] = Vector("Zara","Nuha","Ayan")

```

这里，z 被声明为具有三个成员的字符串向量。可以使用如下命令添加值 -

### 命令

```
var vector1: Vector[String] = z + "Naira";

```

## 处理向量

下面是一个示例程序，展示了如何创建、初始化和处理 Vector -

### 例子

```
import scala.collection.immutable.Vector
object Demo {
   def main(args: Array[String]) = {
      var vector: Vector[String] = Vector("Zara","Nuha","Ayan");
      // Add an element
      var vector1: Vector[String] = vector :+ "Naira";
      // Reverse an element
      var vector2: Vector[String] = vector.reverse;
      // sort a vector
      var vector3: Vector[String] = vector1.sorted;
      println(vector);
      println(vector1);
      println(vector2);
      println(vector3);	  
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
Vector(Zara, Nuha, Ayan)
Vector(Zara, Nuha, Ayan, Naira)
Vector(Ayan, Nuha, Zara)
Vector(Ayan, Naira, Nuha, Zara)

```