# Scala 集合 - 多维数组

在许多情况下，您需要定义和使用多维数组（即元素为数组的数组）。例如，矩阵和表是可以实现为二维数组的结构示例。

以下是定义二维数组的示例：

```scala
var myMatrix = ofDim[Int](3,3)
```

这是一个具有三个元素的数组，每个元素都是具有三个元素的整数数组。

尝试以下示例程序来处理多维数组。

## 例子

```scala
import Array._
object Demo {
   def main(args: Array[String]) {
      var myMatrix = ofDim[Int](3,3)
      // build a matrix
      for (i <- 0 to 2) {
         for ( j <- 0 to 2) {
            myMatrix(i)(j) = j;
         }
      }
      // Print two dimensional array
      for (i <- 0 to 2) {
         for ( j <- 0 to 2) {
            print(" " + myMatrix(i)(j));
         }
         println();
      }
   }
}
```

将上述程序保存在 `Demo.scala` 中。以下命令用于编译和执行该程序。

## 命令

```shell
> scalac Demo.scala
> scala Demo
```

## 输出

```
0 1 2
0 1 2
0 1 2
```