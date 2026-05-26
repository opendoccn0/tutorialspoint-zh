# Scala 集合 - Zip 方法

`zip()` 方法是 `IterableLike` 特征的成员，它用于将集合合并到当前集合，结果是来自两个集合的元组元素对的集合。

## 句法

以下是 `zip` 方法的语法。

```scala
def zip[B](that: GenIterable[B]): Iterable[(A, B)]
```

这里，`zip` 方法接受一个集合作为参数。此方法返回更新后的对集合作为结果。

## 用法

下面是一个展示如何使用 `zip` 方法的示例程序。

### 例子

```scala
object Demo {
   def main(args: Array[String]) = {
      val list = List(1, 2, 3 ,4)
      val list1 = List("A", "B", "C", "D")
      //apply operation to create a zip of list
      val list2 = list zip list1
      //print list
      println(list2)      
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

## 命令

```
scalac Demo.scala
scala Demo
```

## 输出

```
List((1,A), (2,B), (3,C), (4,D))
```