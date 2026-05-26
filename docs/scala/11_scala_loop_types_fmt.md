# Scala - 循环语句

---

本章将带您了解 Scala 编程语言中的循环控制结构。

可能存在一种情况，当您需要多次执行一段代码时。一般来说，语句是按顺序执行的：首先执行函数中的第一个语句，然后执行第二个语句，依此类推。

编程语言提供了各种控制结构，允许更复杂的执行路径。

循环语句允许我们多次执行一条语句或一组语句，以下是大多数编程语言中循环语句的一般形式 -

## 流程图

![循环架构](img/c0b61436125e25686b9cf85d8a5900ee.png)

Scala 编程语言提供以下类型的循环来处理循环需求。单击表中的以下链接查看其详细信息。

| 先生编号 | 循环类型和描述 |
|---|---|
| 1 | **[while 循环](/scala/scala_while_loop.htm "Scala while 循环")** 当给定条件为真时，重复一个语句或一组语句。它在执行循环体之前测试条件。 |
| 2 | **[do-while 循环](/scala/scala_do_while_loop.htm "CScala+ do...while 循环")** 与 while 语句类似，只不过它测试循环体末尾的条件。 |
| 3 | **[for循环](/scala/scala_for_loop.htm "CScala+ for 循环")** 多次执行一系列语句并缩写管理循环变量的代码。 |

## 循环控制语句

循环控制语句改变其正常顺序的执行。当执行离开作用域时，在该作用域中创建的所有自动对象都将被销毁。因此，Scala 不像 Java 那样支持`break`或`continue`语句，但从 Scala 2.8 版本开始，有一种方法可以打破循环。单击以下链接查看详细信息。

| 先生编号 | 控制语句和描述 |
|---|---|
| 1 | **[中断语句](/scala/scala_break_statement.htm "Scala 中断语句")** 终止**循环**语句并将执行转移到紧接着循环后面的语句。 |

## 无限循环

如果条件永远不会变为假，则循环将成为无限循环。如果您使用 Scala，那么`while`循环是实现无限循环的最佳方式。

下面的程序实现了无限循环。

### 例子

```scala
object Demo {
   def main(args: Array[String]) {
      var a = 10;

      // An infinite loop.
      while( true ){
         println( "Value of a: " + a );
      }
   }
}
```

将上述程序保存在`Demo.scala`中。以下命令用于编译和执行该程序。

### 命令

```
> scalac Demo.scala
> scala Demo
```

### 输出

如果执行上面的代码，它将进入无限循环，您可以通过按 `Ctrl + C` 键终止该循环。

```
Value of a: 10
Value of a: 10
Value of a: 10
Value of a: 10
…………….
```