# Scala 集合 - 扁平化方法

* * *

`flatten()` 方法是 `GenericTraversableTemplate` 特征的一个成员，它通过合并子集合返回单个元素集合。

## 句法

以下是 `flatten` 方法的语法。

```
def flatten[B]: Traversable[B]

```

这里，`f：(A)？GenTraversableOnce[B]` 是应用于集合的每个元素的谓词或条件。此方法返回包含满足给定条件的迭代器的匹配元素的 `Option` 元素。

## 用法

下面是一个展示如何使用展平方法的示例程序 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val list = List(List(1,2), List(3,4))
      //apply operation
      val result = list.flatten
      //print result
      println(result)      
   }
}
```

将上述程序保存在`Demo.scala`中。以下命令用于编译和执行该程序。

## 命令

```
\>scalac Demo.scala
\>scala Demo
```

## 输出

```
List(1, 2, 3, 4)
```