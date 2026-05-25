# Scala 集合 - FoldRight 方法

* * *

FoldRight() 方法是 TraversableOnce 特征的成员，它用于折叠集合的元素。它按从右到左的顺序导航元素。

## 句法

以下是foldRight方法的语法。

```
def foldRight[B](z: B)(op: (B, A) ? B): B

```

这里，fold 方法将关联二元运算符函数作为参数。该方法返回结果值。

## 用法

下面是一个示例程序，展示了如何使用 FoldRight 方法 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val list = List(1, 2, 3 ,4)
      //apply operation to get sum of all elements of the list
      val result = list.foldRight(0)(_ + _)
      //print result
      println(result)      
   }
}

```

这里我们将 0 作为初始值传递给 FoldRight 函数，然后添加所有值。将上述程序保存在**Demo.scala**中。以下命令用于编译和执行该程序。

## 命令

```
\>scalac Demo.scala
\>scala Demo

```

## 输出

```
10

```