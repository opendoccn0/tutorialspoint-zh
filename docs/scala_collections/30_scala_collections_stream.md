# Scala 集合 - Stream

* * *

Scala Stream 是具有延迟计算功能的特殊列表。在 scala 流中，元素仅在需要时才被求值。Stream 支持惰性计算并且具有高性能。

## 声明流变量

以下是声明 Stream 变量的语法。

### 句法

```
val stream = 1 #:: 2 #:: 3 #:: Stream.empty

```

这里，stream 被声明为数字流。这里1是流的头部，2、3是流的尾部。Stream.empty 标记流的结束。可以使用如下命令检索值 -

### 命令

```
stream.take(2)

```

## 处理流

下面是一个示例程序，展示了如何创建、初始化和处理流 -

### 例子

```
import scala.collection.immutable.Stream
object Demo {
   def main(args: Array[String]) = {
      val stream = 1 #:: 2 #:: 3 #:: Stream.empty
      // print stream
      println(stream)
      // Print first two elements	
      stream.take(2).print
      println()
      // Create an empty stream
      val stream1: Stream[Int] = Stream.empty[Int]
      // Print element
      println(s"Stream: $stream1")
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
Stream(1, <not computed>)
1, 2
Stream: Stream()

```