# Scala 集合 - `Seq`

* * *

Scala `Seq` 是表示不可变序列的特征。该结构提供基于索引的访问和各种实用方法来查找元素、它们的出现和子序列。`Seq` 维护插入顺序。

## 声明 `Seq` 变量

这里是声明 `Seq` 变量的语法。

### 句法

```
val seq: Seq[Int] = Seq(1, 2, 3, 4, 5)
```

这里，`seq` 被声明为数字的 `Seq`。`Seq` 提供如下命令 -

### 命令

```
val isPresent = seq.contains(4);
val contains = seq.endsWith(Seq(4,5));
var lastIndexOf = seq.lasIndexOf(5);
```

## 处理顺序

下面是一个示例程序，展示了如何创建、初始化和处理 `Seq` -

### 例子

```
import scala.collection.immutable.Seq
object Demo {
   def main(args: Array[String]) = {
      var seq = Seq(1, 2, 3, 4, 5, 3)
      // Print seq elements
      seq.foreach{(element:Int) => print(element + " ")}
      println()
      println("Seq ends with (5,3): " + seq.endsWith(Seq(5, 3)))
      println("Seq contains 4: " + seq.contains(4))
      println("Last index of 3: " + seq.lastIndexOf(3))
      println("Reversed Seq" + seq.reverse)           
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

### 命令

```
\>scalac Demo.scala
\>scala Demo
```

### 输出

```
1 2 3 4 5 3
Seq ends with (5,3): true
Seq contains 4: true
Last index of 3: 5
Reversed SeqList(3, 5, 4, 3, 2, 1)
```