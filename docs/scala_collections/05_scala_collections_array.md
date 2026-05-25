# Scala 集合 - 数组

* * *

Scala 提供了一种数据结构，即**数组**，它存储相同类型元素的固定大小的顺序集合。数组用于存储数据的集合，但将数组视为相同类型的变量的集合通常更有用。

您可以声明一个数组变量（例如numbers）并使用numbers[0]、numbers[1]和...、numbers[99]来表示，而不是声明单个变量（例如number0、number1、...和number99）个体变量。本教程介绍如何声明数组变量、创建数组以及使用索引变量处理数组。数组第一个元素的索引是数字零，最后一个元素的索引是元素总数减一。

## 声明数组变量

要在程序中使用数组，必须声明一个变量来引用该数组，并且必须指定该变量可以引用的数组类型。

以下是声明数组变量的语法。

### 句法

```
var z:Array[String] = new Array[String](3)

or

var z = new Array[String](3)

```

此处，z 被声明为最多可容纳三个元素的字符串数组。可以将值分配给各个元素或访问各个元素，这可以通过使用如下命令来完成 -

### 命令

```
z(0) = "Zara"; z(1) = "Nuha"; z(4/2) = "Ayan"

```

这里，最后一个示例表明，一般来说，索引可以是产生整数的任何表达式。还有另一种定义数组的方法 -

```
var z = Array("Zara", "Nuha", "Ayan")

```

下图代表一个数组**myList**。这里，**myList**保存十个双精度值，索引从 0 到 9。

![斯卡拉数组](img/1ebb8e54e42187fd414d38836b37bada.png)

## 处理数组

在处理数组元素时，我们经常使用循环控制结构，因为数组中的所有元素都具有相同的类型并且数组的大小是已知的。

下面是一个示例程序，展示了如何创建、初始化和处理数组 -

### 例子

```
object Demo {
   def main(args: Array[String]) {
      var myList = Array(1.9, 2.9, 3.4, 3.5)

      // Print all the array elements
      for ( x <- myList ) {
         println( x )
      }
      // Summing all elements
      var total = 0.0;
      for ( i <- 0 to (myList.length - 1)) {
         total += myList(i);
      }
      println("Total is " + total);
      // Finding the largest element
      var max = myList(0);
      for ( i <- 1 to (myList.length - 1) ) {
         if (myList(i) > max) max = myList(i);
      }
      println("Max is " + max);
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
1.9
2.9
3.4
3.5
Total is 11.7
Max is 3.5

```

Scala并不直接支持各种数组操作，而是提供了各种方法来处理任意维度的数组。如果你想使用不同的方法，那么需要导入**Array._**包。