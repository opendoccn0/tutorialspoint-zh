# Scala 集合 - Map 方法

* * *

map() 方法是 TraversableLike 特征的成员，它用于对集合的每个元素运行谓词方法。它返回一个新集合。

## 句法

以下是map方法的语法。

```
def map[B](f: (A) ? B): Traversable[B]

```

这里，map 方法将一个 prediate 函数作为参数。此方法返回更新后的集合。

## 用法

下面是一个展示如何使用map方法的示例程序 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val list = List(1, 2, 3 ,4)
      //apply operation to get twice of each element.
      val result = list.map(_ * 2)
      //print result
      println(result)      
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
List(2, 4, 6, 8)

```