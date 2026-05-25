# Scala 集合 - ArrayBuffer

* * *

Scala 提供了一个数据结构 ArrayBuffer **，**它可以在初始大小不足时更改大小。由于数组的大小是固定的，并且数组中不能占用更多的元素，因此ArrayBuffer是大小灵活的数组的替代方案。

ArrayBuffer 在内部维护一个当前大小的数组来存储元素。添加新元素时，会检查大小。如果底层数组已满，则会创建一个新的更大数组，并将所有元素复制到更大数组中。

## 声明 ArrayBuffer 变量

以下是声明 ArrayBuffer 变量的语法。

### 句法

```
var z = ArrayBuffer[String]()

```

这里，z 被声明为字符串数组缓冲区，最初为空。可以使用如下命令添加值 -

### 命令

```
z += "Zara";
z += "Nuha";
z += "Ayan";

```

## 处理数组缓冲区

下面是一个示例程序，展示了如何创建、初始化和处理 ArrayBuffer -

### 例子

```
import scala.collection.mutable.ArrayBuffer 
object Demo {
   def main(args: Array[String]) = {
      var myList = ArrayBuffer("Zara","Nuha","Ayan")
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
ArrayBuffer(Zara, Nuha, Ayan)
ArrayBuffer(Zara, Nuha, Ayan, Welcome, To, Tutorialspoint)
Nuha

```