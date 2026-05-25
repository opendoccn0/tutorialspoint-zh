# Scala 集合 - 队列

* * *

队列是先进先出、先进先出的数据结构，允许以先进先出的方式插入和检索元素。

## 声明队列变量

以下是声明队列变量的语法。

### 句法

```
val queue = Queue(1, 2, 3, 4, 5)

```

这里，队列被声明为数字队列。可以使用如下命令在前面添加值 -

### 命令

```
queue.enqueue(6)

```

可以使用如下命令在前面检索值 -

### 命令

```
queue.dequeue()

```

## 处理队列

下面是一个示例程序，展示了如何创建、初始化和处理队列 -

### 例子

```
import scala.collection.mutable.Queue
object Demo {
   def main(args: Array[String]) = {
      var queue = Queue(1, 2, 3, 4, 5);
      // Print queue elements
      queue.foreach{(element:Int) => print(element + " ")}
      println();
      // Print first element
      println("First Element: " + queue.front)
      // Add an element
      queue.enqueue(6);
      // Print queue elements
      queue.foreach{(element:Int) => print(element+ " ")}
      println();
      // Remove an element
      var dq = queue.dequeue;
      // Print dequeued element
      println("Dequeued Element: " + dq)
      // Print queue elements
      queue.foreach{(element:Int) => print(element+ " ")}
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
1 2 3 4 5
First Element: 1
1 2 3 4 5 6
Dequeued Element: 1
2 3 4 5 6

```