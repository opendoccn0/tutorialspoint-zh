# Scala 集合 - Drop 方法

* * *

drop() 方法是 List 使用的方法，用于选择列表中除前 n 个元素之外的所有元素。

## 句法

以下是 drop 方法的语法。

```
def drop(n: Int): List[A]

```

这里，n 是要从列表中删除的元素的数量。此方法返回列表中除前 n 个元素之外的所有元素。

## 用法

下面是一个示例程序，展示了如何使用 drop 方法 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val list = List(1, 2, 3, 4, 5)
      // print list
      println(list)
      //apply operation
      val result = list.drop(3)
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
List(1, 2, 3, 4, 5)
List(4, 5)

```