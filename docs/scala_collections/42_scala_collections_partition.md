# Scala 集合 - 分区方法

* * *

partition() 方法是 TraversableLike 特征的成员，它用于对集合的每个元素运行谓词方法。它返回两个集合，一个集合是满足给定谓词函数的元素的集合，另一个集合是不满足给定谓词函数的元素的集合。

## 句法

以下是map方法的语法。

```
def partition(p: (A) ? Boolean): (Repr, Repr)

```

这里，分区方法采用前置函数作为参数。此方法返回集合。

## 用法

下面是一个展示如何使用分区方法的示例程序 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val list = List(1, 2, 3, 4, 5, 6, 7)
      //apply operation to get twice of each element.
      val (result1, result2) = list.partition(x=>{x % 3 == 0})
      //print result
      println(result1)
      println(result2)      
   }
}

```

将上述程序保存在**Demo.scala**中。以下命令用于编译和执行该程序。

## 命令

```
\>scalac Demo.scala
\>scala Demo

```

## 输出

```
List(3, 6)
List(1, 2, 4, 5, 7)

```