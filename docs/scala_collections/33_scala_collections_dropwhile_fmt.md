# Scala 集合 - DropWhile 方法

---

`dropWhile()` 方法是 `List` 用于删除满足给定条件的所有元素的方法。

## 句法

以下是 `dropWhile` 方法的语法。

```
def dropWhile(p: (A) => Boolean): List[A]
```

这里，`p: (A) => Boolean` 是应用于列表中每个元素的谓词或条件。此方法返回列表中除删除的元素之外的所有元素。

## 用法

下面是一个示例程序，展示了如何使用 `dropWhile` 方法 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val list = List(3, 6, 9, 4, 2)
      // print list
      println(list)
      //apply operation
      val result = list.dropWhile(x=>{x % 3 == 0})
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
List(3, 6, 9, 4, 2)
List(4, 2)
```