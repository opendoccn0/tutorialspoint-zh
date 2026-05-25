# Scala 集合 - 过滤方法

* * *

filter() 方法是 List 用于选择满足给定谓词的所有元素的方法。

## 句法

以下是filter方法的语法。

```
def filter(p: (A) => Boolean): List[A]

```

这里，p: (A) => Boolean 是应用于列表中每个元素的谓词或条件。该方法返回列表中满足给定条件的所有元素。

## 用法

下面是一个展示如何使用过滤方法的示例程序 -

## 例子

```
object Demo {
   def main(args: Array[String]) = {
      val list = List(3, 6, 9, 4, 2)
      // print list
      println(list)
      //apply operation
      val result = list.filter(x=>{x % 3 == 0})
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
List(3, 6, 9, 4, 2)
List(3, 6, 9)

```