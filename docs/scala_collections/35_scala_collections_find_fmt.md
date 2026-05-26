# Scala 集合 - 查找方法

* * *

`find()` 方法是迭代器用来查找满足给定谓词的元素的方法。

## 句法

下面是`find`方法的语法。

```
def find(p: (A) => Boolean): Option[A]
```

这里，`p: (A) => Boolean` 是要应用于迭代器的每个元素的谓词或条件。此方法返回包含满足给定条件的迭代器的匹配元素的 `Option` 元素。

## 用法

下面是一个示例程序，展示了如何使用 `find` 方法 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val iterator = Iterator(3, 6, 9, 4, 2)
      //apply operation
      val result = iterator.find(x=>{x % 3 == 0})
      //print result
      println(result)      
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

## 命令

```
\>scalac Demo.scala
\>scala Demo
```

## 输出

```
Some(3)
```