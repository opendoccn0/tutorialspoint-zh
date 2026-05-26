# Scala 集合 - Map 方法

## 句法

以下是`map`方法的语法。

```
def map[B](f: (A) ? B): Traversable[B]
```

这里，`map`方法将一个`prediate`函数作为参数。此方法返回更新后的集合。

## 用法

下面是一个展示如何使用`map`方法的示例程序。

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

将上述程序保存在`Demo.scala`中。以下命令用于编译和执行该程序。

## 命令

```
\>scalac Demo.scala
\>scala Demo
```

## 输出

```
List(2, 4, 6, 8)
```