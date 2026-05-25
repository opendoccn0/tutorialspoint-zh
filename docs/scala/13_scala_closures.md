# Scala - 闭包

* * *

闭**包**是一种函数，其返回值取决于该函数外部声明的一个或多个变量的值。

下面是带有匿名函数的代码。

```
val multiplier = (i:Int) => i * 10

```

这里函数体中使用的唯一变量 i * 10 是 i，它被定义为函数的参数。尝试以下代码 -

```
val multiplier = (i:Int) => i * factor

```

乘法器中有两个自由变量：**i**和**Factor**。其中之一，i，是函数的形式参数。因此，每次调用乘法器时它都会绑定到一个新值。然而，**factor**并不是一个形式参数，那么它到底是什么？让我们再添加一行代码。

```
var factor = 3
val multiplier = (i:Int) => i * factor

```

现在，**factor**引用了函数外部但在封闭范围内的变量。该函数每次都会引用**因子并读取其当前值。**如果一个函数没有外部引用，那么它本身就是封闭的。不需要外部上下文。

尝试以下示例程序。

## 例子

```
object Demo {
   def main(args: Array[String]) {
      println( "multiplier(1) value = " +  multiplier(1) )
      println( "multiplier(2) value = " +  multiplier(2) )
   }
   var factor = 3
   val multiplier = (i:Int) => i * factor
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
multiplier(1) value = 3
multiplier(2) value = 6

```