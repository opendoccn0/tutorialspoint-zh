# Scala 集合 - 折叠方法

* * *

`Fold()` 方法是 `TraversableOnce` 特征的成员，它用于折叠集合的元素。

## 句法

以下是折叠方法的语法。

```scala
def fold[A1 >: A](z: A1)(op: (A1, A1) ? A1): A1
```

这里，`fold` 方法将关联二元运算符函数作为参数。此方法将结果作为值返回。它将第一个输入视为初始值，将第二个输入视为函数（以累积值和当前项作为输入）。

## 用法

下面是一个展示如何使用折叠方法的示例程序 -

## 例子

```scala
object Demo {
   def main(args: Array[String]) = {
      val list = List(1, 2, 3 ,4)
      //apply operation to get sum of all elements of the list
      val result = list.fold(0)(_ + _)
      //print result
      println(result)      
   }
}
```

这里我们将 0 作为初始值传递给折叠函数，然后将所有值相加。将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

## 命令

```
\>scalac Demo.scala
\>scala Demo
```

## 输出

```